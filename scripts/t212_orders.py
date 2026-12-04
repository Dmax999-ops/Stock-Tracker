#!/usr/bin/env python3
"""
TRADING 212 ORDER BOT.

Every weekday shortly after the US market opens it:
  1. reads last night's plan (docs/plan.json -- what the strategy holds)
  2. reads your REAL Trading 212 account through the API: cash, positions,
     pending orders (only if the T212_API_KEY / T212_API_SECRET secrets exist;
     otherwise it pretends the account is new, holding just the set-up deposit)
  3. works out the exact orders that would bring the account in line with the
     strategy: which stock, how many shares, about how many pounds, and why
  4. runs safety checks on them
  5. writes docs/ORDERS.md, logs to data/orders_log.jsonl, and emails you
     when there is anything to do

Two modes, chosen by the repository variable T212_MODE:
  dry-run (default) : works out and emails the orders. Nothing is ever sent.
  live              : the same, then the workflow PAUSES until you press
                      "Approve" in GitHub (the t212-live environment). Only then
                      is this script run again with --execute, which:
                        * refuses outside US market hours (9:35-15:50 New York)
                        * re-reads the account and re-works the orders from scratch
                        * refuses any order that was not in the list you approved
                        * sends SELLS first, waits for them to fill, re-reads the
                          account, sends stock BUYS, waits, then puts spare cash
                          in the tracker
                        * stops at the first problem and emails you what happened
To switch trading off at any moment: set T212_MODE to dry-run (or delete it).

How the orders are worked out (no rebalancing, just the strategy's own moves):
  * market switch OFF   -> sell every stock and the tracker, buy the bond fund
  * a stock you hold that the strategy no longer holds -> SELL all of it
  * a stock the strategy holds that you don't            -> BUY one slot
        new account : the same split as the plan's "Starting from scratch" list
        otherwise   : one tenth of the account, paid for by selling tracker
  * bond fund held while the switch is ON -> sell it, buy the tracker
  * spare cash (sale proceeds, dividends, a deposit) -> into the tracker
"""
from __future__ import annotations

import base64
import json
import math
import re
import os
import sys
import time
from pathlib import Path

import pandas as pd

LIVE = "https://live.trading212.com/api/v0"
DOCS = Path("docs")
LOG = Path("data/orders_log.jsonl")
CARRY = Path("data/t212_carry.json")   # tickers whose buy Trading 212 refused -- retried first at the next run.
                                       # Tickers only: no amounts, so nothing about the account is published.


def load_carry() -> list[str]:
    try:
        return list(json.loads(CARRY.read_text()).get("tickers", []))
    except Exception:                                          # noqa: BLE001
        return []


def load_sold() -> dict[str, str]:
    """Stocks sold by the strategy whose money hasn't reached the tracker yet: {ticker: date}.
    Tickers and dates only -- the amount is read from Trading 212 each run, never stored."""
    try:
        return dict(json.loads(CARRY.read_text()).get("sold", {}))
    except Exception:                                          # noqa: BLE001
        return {}


def sale_proceeds(api, sold: dict[str, str]) -> float:
    """£ raised by the strategy's sales listed in `sold`, from Trading 212's order history."""
    tot = 0.0
    for tk, since in sold.items():
        try:
            page = api.get(f"/equity/history/orders?ticker={tk}&limit=50", wait=11)
        except Exception:                                      # noqa: BLE001
            continue
        for it in (page.get("items", []) if isinstance(page, dict) else page or []):
            o, f = it.get("order") or {}, it.get("fill") or {}
            if not f or str(f.get("filledAt", ""))[:10] < since:
                continue
            side = str(o.get("side") or ("BUY" if float(f.get("quantity") or 0) > 0 else "SELL")).upper()
            if side == "SELL":
                tot += abs(float((f.get("walletImpact") or {}).get("netValue") or 0))
    return tot
CFG = Path("config/t212.yml")


# ---------------------------------------------------------------------------
# Trading 212 API
# ---------------------------------------------------------------------------

class T212:
    def __init__(self, key: str, secret: str, base: str = LIVE):
        import requests
        self.s = requests.Session()
        tok = base64.b64encode(f"{key}:{secret}".encode()).decode()
        self.s.headers["Authorization"] = f"Basic {tok}"
        self.base = base
        self._inst = None

    def get(self, path: str, wait: float = 1.2, timeout: int = 60):
        """GET with retries. Reading is safe to repeat, so slow replies, dropped
        connections and Trading 212 server errors are retried with growing waits."""
        import requests
        last = ""
        for attempt in range(6):
            try:
                r = self.s.get(self.base + path, timeout=timeout)
            except (requests.Timeout, requests.ConnectionError) as e:
                last = f"no reply ({type(e).__name__})"
                time.sleep(15 * (attempt + 1))
                continue
            if r.status_code == 429:                      # rate limit: wait and retry
                time.sleep(int(r.headers.get("x-ratelimit-reset-in", 0) or 0) or 10 * (attempt + 1))
                last = "rate limit"
                continue
            if r.status_code in (401, 403):
                raise PermissionError(f"Trading 212 refused {path} ({r.status_code}): check the API key "
                                      "and that it is allowed to read the account")
            if r.status_code >= 500:                      # Trading 212 having a moment
                last = f"server error {r.status_code}"
                time.sleep(15 * (attempt + 1))
                continue
            r.raise_for_status()
            time.sleep(wait)
            return r.json()
        raise RuntimeError(f"Trading 212 did not answer {path} after 6 tries ({last})")

    def instruments(self):
        """The full list of tradable instruments -- large and slow, so read once per run."""
        if self._inst is None:
            self._inst = self.get("/equity/metadata/instruments", wait=1, timeout=180)
        return self._inst

    def market_order(self, ticker: str, qty: float) -> tuple[bool, dict | str]:
        """One market order. qty > 0 buys, qty < 0 sells. Never retried blindly (not idempotent)."""
        import requests
        for attempt in range(3):
            try:
                r = self.s.post(self.base + "/equity/orders/market", timeout=60,
                                json={"ticker": ticker, "quantity": qty, "extendedHours": False})
            except (requests.Timeout, requests.ConnectionError) as e:
                # the order may or may not have gone through: never resend it blindly
                return False, f"NO REPLY from Trading 212 ({type(e).__name__}) -- this order may have been placed"
            if r.status_code == 429:
                time.sleep(15)
                continue                                   # rate limited: nothing was placed
            time.sleep(1.5)
            if r.ok:
                return True, r.json()
            return False, f"{r.status_code}: {r.text[:300]}"
        return False, "rate limited three times"


def floor_to(x: float, d: int = 2) -> float:
    return math.floor(x * 10 ** d) / 10 ** d


def ceil_to(x: float, d: int = 2) -> float:
    return math.ceil(x * 10 ** d - 1e-9) / 10 ** d


def yahoo_price_gbp(symbol: str) -> float | None:
    """Last close of a London-listed fund in pounds (Yahoo quotes some in pence)."""
    if not symbol:
        return None
    try:
        import yfinance as yf
        s = yf.download(symbol, period="10d", auto_adjust=True, progress=False)["Close"]
        s = (s.iloc[:, 0] if isinstance(s, pd.DataFrame) else s).dropna()
        p = float(s.iloc[-1])
        return p / 100 if p > 1000 else p                 # pence -> pounds
    except Exception:                                      # noqa: BLE001
        return None


# ---------------------------------------------------------------------------
# the account
# ---------------------------------------------------------------------------

def read_account(api: T212 | None, plan: dict) -> dict:
    """Cash, positions and pending orders. Without an API key: a new account holding the deposit."""
    if api is None:
        su = (plan.get("strategy") or {}).get("setup") or {}
        dep = float(su.get("deposit") or (plan.get("strategy") or {}).get("pot") or 10_000)
        return {"real": False, "currency": "GBP", "cash": dep, "total": dep, "positions": {},
                "pending": [], "instruments": None}
    summ = api.get("/equity/account/summary", wait=5.5)
    pos = api.get("/equity/positions")
    try:                                   # needs the "orders" read permission; fine without it
        pend = api.get("/equity/orders", wait=5.5)
    except PermissionError:
        pend = None
    inst = api.instruments()
    P = {}
    for p in pos:
        tk = p["instrument"]["ticker"]
        q = float(p.get("quantity") or 0)
        v = float((p.get("walletImpact") or {}).get("currentValue") or 0)
        wi = p.get("walletImpact") or {}
        P[tk] = {"qty": q, "avail": float(p.get("quantityAvailableForTrading", q) or 0), "value": v,
                 "cost": float(wi.get("totalCost") or 0), "pl": float(wi.get("unrealizedProfitLoss") or 0),
                 "price_gbp": v / q if q else None, "name": p["instrument"].get("name", tk),
                 "price": float(p.get("currentPrice") or 0), "currency": p["instrument"].get("currency")}
    return {"real": True, "currency": summ.get("currency"), "id": summ.get("id"),
            "cash": float((summ.get("cash") or {}).get("availableToTrade") or 0),
            "total": float(summ.get("totalValue") or 0), "positions": P, "pending": pend,
            "summary": summ if isinstance(summ, dict) else {},
            "sale_cash": sale_proceeds(api, load_sold()) if load_sold() else 0.0,
            "instruments": inst}


def read_deposits(api: T212) -> list[tuple[str, float]] | None:
    """Money in (+) and out (-) of the account, oldest first: [(date, £)]. None if the key
    isn't allowed to read transactions. Email only -- never written to the repository."""
    out, path = [], "/history/transactions?limit=50"
    try:
        for _ in range(40):
            page = api.get(path, wait=11)                  # 6 requests a minute
            items = page.get("items", []) if isinstance(page, dict) else (page or [])
            for it in items:
                typ = str(it.get("type", "")).upper()
                amt = float(it.get("amount") or 0)
                when = str(it.get("dateTime") or it.get("date") or "")[:10]
                if typ == "DEPOSIT" and when:
                    out.append((when, abs(amt)))
                elif typ in ("WITHDRAW", "WITHDRAWAL") and when:
                    out.append((when, -abs(amt)))
            nxt = page.get("nextPagePath") if isinstance(page, dict) else None
            if not nxt:
                break
            path = nxt.split("/api/v0", 1)[-1] if "/api/v0" in nxt else nxt
    except PermissionError:
        return None
    return sorted(out)


def resolver(instruments):
    """Plan symbol (Yahoo style, e.g. BRK-B) -> Trading 212 ticker. Unverified without the API."""
    by_short = {}
    for i in instruments or []:
        by_short.setdefault(str(i.get("shortName", "")).upper(), []).append(i)

    def us(sym: str) -> tuple[str, bool]:
        s = sym.upper()
        guess = s.replace("-", "_").replace(".", "_") + "_US_EQ"
        if instruments is None:
            return guess, False
        for cand in (s, s.replace("-", "."), s.replace("-", "/"), s.replace("-", "")):
            hits = [i for i in by_short.get(cand, []) if i.get("currencyCode") == "USD"
                    and i.get("type") in ("STOCK", "ETF")]
            hits.sort(key=lambda i: not str(i["ticker"]).endswith("_US_EQ"))
            if hits:
                return hits[0]["ticker"], True
        return guess, False

    def london(short: str) -> tuple[str, bool]:
        guess = f"{short}l_EQ"
        if instruments is None or not short:
            return guess, False
        hits = [i for i in by_short.get(short.upper(), []) if i.get("currencyCode") in ("GBP", "GBX")]
        return (hits[0]["ticker"], True) if hits else (guess, False)
    return us, london


# ---------------------------------------------------------------------------
# the orders
# ---------------------------------------------------------------------------

def work_out(plan: dict, acct: dict, cfg: dict) -> dict:
    res = plan["strategy"]
    rate = float(res.get("usd_per_gbp") or 1.0)
    fxf = float(cfg.get("fx_fee", 0.0015))
    buf = float(cfg.get("price_buffer", 0.015))
    minimum = float(cfg.get("min_order_gbp", 25))
    us, london = resolver(acct["instruments"])
    tr_tk, tr_ok = london(cfg.get("tracker", "VUAG"))
    bd_tk, bd_ok = london(cfg.get("bond", "")) if cfg.get("bond") else ("", False)
    ignore = {str(x) for x in cfg.get("ignore") or []}
    P = {k: v for k, v in acct["positions"].items() if k not in ignore}

    tr_px = (P.get(tr_tk) or {}).get("price_gbp") or yahoo_price_gbp(cfg.get("tracker_yahoo", ""))
    bd_px = (P.get(bd_tk) or {}).get("price_gbp") or yahoo_price_gbp(cfg.get("bond_yahoo", ""))

    want = {}                                   # T212 ticker -> plan holding
    unverified = []
    for h in res.get("holdings", []):
        tk, ok = us(h["ticker"])
        want[tk] = h
        if not ok:
            unverified.append(f"{h['ticker']} → {tk}")
    if not tr_ok:
        unverified.append(f"tracker {cfg.get('tracker')} → {tr_tk}")

    stocks_held = {k: v for k, v in P.items() if k not in (tr_tk, bd_tk)}
    left_alone = {k: v for k, v in stocks_held.items() if not k.endswith("_US_EQ")}
    stocks_held = {k: v for k, v in stocks_held.items() if k.endswith("_US_EQ")}
    tr_val = (P.get(tr_tk) or {}).get("value", 0.0)
    bd_val = (P.get(bd_tk) or {}).get("value", 0.0)
    # T212_INVEST_CASH (repository variable): 'on' = any cash in the account is invested,
    # 'off' = cash already in the account is left alone (held as cash)
    invest_cash = str(cfg.get("invest_cash", "on")).strip().lower() not in ("off", "no", "false", "0")
    reserved = 0.0 if invest_cash else acct["cash"]
    cash = acct["cash"] - reserved
    total = cash + tr_val + bd_val + sum(v["value"] for v in stocks_held.values())

    sells, buys, notes = [], [], []

    def sell_all(tk, pos, why, name=None):
        sells.append({"side": "SELL", "ticker": tk, "name": name or pos.get("name", tk),
                      "qty": -float(pos["avail"]), "gbp": pos["value"], "why": why})
        return pos["value"] * (1 - (fxf if tk.endswith("_US_EQ") else 0))

    def buy_stock(tk, h, gbp, why):
        p = h.get("price_usd")
        if not p:
            notes.append(f"No price for {h['ticker']} -- order skipped")
            return 0.0
        # price per share in pounds: last night's close, or Trading 212's live price if it is
        # higher (prices can rise during the day; sizing from the old close ran out of cash)
        px = p / rate
        live = (P.get(tk) or {}).get("price_gbp")
        if live and live > px:
            px = live
        q = floor_to(gbp * (1 - buf / 3) * (1 - fxf) / px, 2)
        if q <= 0:
            notes.append(f"{h['ticker']}: £{gbp:,.0f} buys less than 0.01 shares -- skipped")
            return 0.0
        buys.append({"side": "BUY", "ticker": tk, "name": h["ticker"], "qty": q,
                     "gbp": q * px * (1 + fxf), "usd_price": p, "why": why})
        return q * px * (1 + fxf)

    def buy_fund(tk, px, gbp, label, why):
        if not tk or not px:
            notes.append(f"Can't buy the {label}: " + ("no fund chosen in config/t212.yml" if not tk
                                                        else "no price found") + f" (£{gbp:,.0f})")
            return 0.0
        q = floor_to(gbp * (1 - buf) / px, 2)
        if q * px >= minimum:
            buys.append({"side": "BUY", "ticker": tk, "name": label, "qty": q, "gbp": q * px,
                         "gbp_price": px, "why": why})
            return q * px
        return 0.0

    if not res.get("market_on", True):
        # everything into the bond fund
        for tk, pos in stocks_held.items():
            cash += sell_all(tk, pos, "Market switch OFF: the S&P 500 closed below its 200-day average 3 days running")
        if tr_val > minimum:
            cash += sell_all(tr_tk, P[tr_tk], "Market switch OFF", "S&P 500 tracker")
        if cash > minimum:
            buy_fund(bd_tk, bd_px, cash, "Bond fund", "Market switch OFF: money waits in bonds")
    else:
        # NEW MONEY: cash already in an account that holds strategy stocks (a deposit,
        # e.g. the next weekly instalment) is split across the strategy's stocks in the
        # same proportions as the plan -- not parked in the tracker
        # money that arrived as a deposit -- the only "new money". Cash raised by a sale earlier
        # in this same run (between the bot's phases) is not a deposit: it goes to the tracker.
        deposit_cash = max(0.0, cash - float(cfg.get("_sold_cash", 0.0)) - float(acct.get("sale_cash") or 0.0))
        if bd_val > minimum:
            cash += sell_all(bd_tk, P[bd_tk], "Market switch back ON: leave bonds", "Bond fund")
        for tk, pos in stocks_held.items():
            if tk not in want:
                if pos["value"] < minimum:
                    # a sliver left over from an earlier sale: sell ALL of it (Trading 212 accepts closing a
                    # whole position however small); if it is refused, it never stops the run
                    cash += sell_all(tk, pos, f"Left over from an earlier sale (£{pos['value']:,.2f}) -- clearing it")
                    sells[-1]["dust"] = True
                    continue
                cash += sell_all(tk, pos, "The strategy has sold it (3 weekly checks in the bottom half)")
        missing = [tk for tk in want if tk not in stocks_held]
        # how much each missing stock should get:
        #   bought by the strategy at its latest weekly check -> one slot, a tenth of the account
        #   held by the strategy for longer (new account, or a buy that never happened)
        #                                                     -> the strategy's current share of the pot
        pot = float(res.get("total_value") or res.get("pot") or 1)
        new_buys = {t for _, a, t, _ in res.get("this_week", []) if a == "BUY"}
        target = {}
        for tk in missing:
            h = want[tk]
            target[tk] = total / 10 if h["ticker"] in new_buys else total * h["value"] / pot
        need = sum(target.values()) - cash
        if need > minimum and tr_val > minimum and tr_px:
            q = min(ceil_to(min(need, tr_val) / tr_px, 2), (P.get(tr_tk) or {}).get("avail", 0))
            sells.append({"side": "SELL", "ticker": tr_tk, "name": "S&P 500 tracker", "qty": -q,
                          "gbp": q * tr_px, "why": "To pay for " + ", ".join(want[t]["ticker"] for t in missing)})
            tr_val -= q * tr_px
            cash += q * tr_px
        wanted = sum(target.values())
        scale = min(1.0, cash / wanted) if wanted else 1.0
        if scale < 0.99:
            notes.append(f"Not enough money for every buy in full (£{cash:,.0f} for £{wanted:,.0f}) "
                         f"-- each buy cut to {scale:.0%}")
        for tk in missing:
            h = want[tk]
            why = ("The strategy bought it: 3 weekly checks in a row in the top 5% of the S&P 500"
                   if h["ticker"] in new_buys else
                   f"The strategy holds it ({h['value'] / pot:.0%} of the pot) and this account doesn't yet")
            if target[tk] * scale >= minimum:
                cash -= buy_stock(tk, h, target[tk] * scale, why)
        # RETRY a refused buy: a stock whose buy Trading 212 refused at an earlier run (e.g. the
        # cash ran short) is topped back up to its planned share first, from the cash it left behind
        for tk in [t for t in load_carry() if t in want and t in stocks_held]:
            h = want[tk]
            gap = total * h["value"] / pot - stocks_held[tk]["value"]
            amt = min(gap, cash * 0.995)
            if amt >= minimum:
                cash -= buy_stock(tk, h, amt, "Retry: this buy was refused at an earlier run -- topped back up "
                                              f"to its planned share ({h['value'] / pot:.0%} of the pot)")
        # whatever cash is left after any catch-up buys is new money (only once stocks are held)
        # money from a SALE is not new money: the strategy puts it in the tracker until the
        # next buy (that is what the plan holds), so only deposited cash is split across stocks
        spare = min(cash, deposit_cash)
        new_money = spare if stocks_held and spare >= float(cfg.get("new_money_min", 100)) else 0.0
        if new_money > minimum:
            skip_weak = int(cfg.get("new_money_skip_weak", 2))
            for tk, h in want.items():
                amt = new_money * h["value"] / pot
                if int(h.get("weeks_weak", 0)) >= skip_weak:
                    notes.append(f"{h['ticker']}: no new money -- weak {h['weeks_weak']} of 3 weeks, may be sold "
                                 "at the next check (its share goes into the tracker)")
                    continue
                if amt >= minimum:
                    cash -= buy_stock(tk, h, amt, f"New money: split like the strategy ({h['value'] / pot:.0%} "
                                                  "of the pot)")
        if cash > minimum:
            cash -= buy_fund(tr_tk, tr_px, cash, "S&P 500 tracker",
                             "The rest waits in the tracker" if not stocks_held else "Spare cash goes into the tracker")
        # one order per stock: merge a catch-up buy and a new-money buy of the same stock
        merged = {}
        for o in buys:
            m = merged.get(o["ticker"])
            if m is None:
                merged[o["ticker"]] = dict(o)
            else:
                m["qty"] = round(m["qty"] + o["qty"], 2)
                m["gbp"] += o["gbp"]
                m["why"] += "; " + o["why"]
        buys[:] = list(merged.values())

    # never sell and buy the tracker in the same run: keep only the difference
    trs = [o for o in sells if o["ticker"] == tr_tk]
    trb = [o for o in buys if o["ticker"] == tr_tk]
    if trs and trb:
        q = sum(o["qty"] for o in trs + trb)
        sells = [o for o in sells if o["ticker"] != tr_tk]
        buys = [o for o in buys if o["ticker"] != tr_tk]
        px = tr_px or 1
        if abs(q) * px >= minimum:
            o = dict(trs[0] if q < 0 else trb[0], qty=round(q, 2), gbp=abs(q) * px)
            (sells if q < 0 else buys).append(o)
    if reserved > 1:
        notes.append(f"£{reserved:,.0f} of cash left uninvested: new-money investing is OFF (T212_INVEST_CASH)")
    orders = sells + buys
    # ---- safety checks ------------------------------------------------------
    as_of = pd.Timestamp(plan.get("as_of", "1970-01-01"))
    age = (pd.Timestamp.now("UTC").tz_localize(None).normalize() - as_of).days
    mx = float(cfg.get("max_order_share", 0.30)) * max(total, 1)
    spend = sum(o["gbp"] for o in buys)
    raise_ = acct["cash"] + sum(o["gbp"] for o in sells)
    checks = [
        ("Plan is up to date", age <= 4, f"plan of {as_of.date()} ({age} days old)"),
        ("Strategy ran without errors", not plan.get("strategy_error"), ""),
        ("Account is in pounds", acct["currency"] == "GBP", str(acct["currency"])),
        ("No orders already waiting", pending_state(acct["pending"])[0], pending_state(acct["pending"])[1]),
        ("Every ticker found on Trading 212", (not unverified) if acct["real"] else None,
         ("; ".join(unverified) if unverified else "all verified") if acct["real"]
         else "not checked yet -- needs the API key"),
        (f"No stock order above {cfg.get('max_order_share', 0.30):.0%} of the account",
         all(o["gbp"] <= mx + 1 for o in orders if o["ticker"].endswith("_US_EQ")),
         "applies to single stocks; whole-account moves into the tracker or bonds are allowed"),
        ("Buys covered by cash + sales", spend <= raise_ + 1, f"buys £{spend:,.0f} vs £{raise_:,.0f}"),
        ("Bond fund chosen for when the market switch is OFF",
         True if bd_tk else (None if res.get("market_on", True) else False),
         "set 'bond' in config/t212.yml before going live" if not bd_tk else bd_tk),
        ("Reading the real account", True if acct["real"] else None,
         "yes" if acct["real"] else "no API key yet -- shown as a new account holding the set-up deposit"),
    ]
    return {"orders": orders, "notes": notes, "checks": checks, "total": total, "cash_after": cash,
            "want": {tk: h["ticker"] for tk, h in want.items()},
            "tracker": tr_tk, "tracker_price": tr_px, "rate": rate, "as_of": str(as_of.date())}


# ---------------------------------------------------------------------------
# live trading (only with --execute, only after your approval in GitHub)
# ---------------------------------------------------------------------------

def market_open_now() -> tuple[bool, str]:
    ny = pd.Timestamp.now("America/New_York")
    ok = ny.weekday() < 5 and (9, 35) <= (ny.hour, ny.minute) <= (15, 50)
    return ok, ny.strftime("%a %H:%M New York time")


def london_open_now() -> bool:
    ln = pd.Timestamp.now("Europe/London")
    return ln.weekday() < 5 and (8, 0) <= (ln.hour, ln.minute) < (16, 30)


def pending_state(pend) -> tuple:
    """(result, detail) for the 'No orders already waiting' check. A London fund order queued
    overnight is expected (it fills at 08:00), so the evening report shows it as information."""
    if pend is None:
        return None, "the key isn't allowed to see orders"
    if not pend:
        return True, "none"
    tks = [str(o.get("ticker") or (o.get("instrument") or {}).get("ticker", "")) for o in pend]
    # only while NO trading can happen (US window shut too): an order run must still stop on it,
    # because Trading 212 does not hold the cash back for a queued order
    if not london_open_now() and not market_open_now()[0] and all(t and not t.endswith("_US_EQ") for t in tks):
        return None, (f"{', '.join(t.split('_')[0].rstrip('l') for t in tks)} order queued for the London "
                      "open at 08:00 -- normal after an evening run")
    return False, f"{len(pend)} pending: " + ", ".join(t.split("_")[0] for t in tks)


def wait_for_fills(api: T212, timeout: int = 180) -> bool:
    """True once no orders are waiting (all filled or cancelled)."""
    end = time.time() + timeout
    while time.time() < end:
        if not api.get("/equity/orders", wait=5.5):
            return True
    return False


def send(api: T212, o: dict, log: list) -> bool:
    """Send one order; if Trading 212 rejects the number of decimals, try fewer."""
    q = float(o["qty"])
    toward0 = lambda x, d: (math.floor if x > 0 else math.ceil)(x * 10 ** d) / 10 ** d   # noqa: E731
    if o["side"] == "SELL":
        # never sell more than is held: round TOWARD zero, exact amount first when selling it all
        tries = ([q] if o.get("all") else []) + [toward0(q, 4), toward0(q, 2), toward0(q, 1), float(int(q))]
    else:
        tries = [round(q, 2), toward0(q, 1), float(int(q))]
    seen = set()
    for qq in tries:
        if qq == 0 or qq in seen:
            continue
        seen.add(qq)
        ok, res = api.market_order(o["ticker"], qq)
        log.append({"side": o["side"], "ticker": o["ticker"], "qty": qq, "gbp": o["gbp"], "ok": ok,
                    "result": res if isinstance(res, str) else res.get("status")})
        if ok and o["side"] == "SELL" and o.get("all") and abs(qq) < abs(q) - 1e-9:
            # sold all but a sliver (rounding): sell what is left so nothing is left behind
            rest = round(q - qq, 6)
            ok2, res2 = api.market_order(o["ticker"], rest)
            log.append({"side": "SELL", "ticker": o["ticker"], "qty": rest, "gbp": 0.0, "ok": ok2,
                        "result": res2 if isinstance(res2, str) else res2.get("status")})
            if not ok2:
                print(f"Trading 212 refused the last sliver of {o['ticker']}: "
                      + re.sub(r"\d", "#", str(res2))[:200], flush=True)
            return True
        if not ok:
            # Trading 212's reason, in the run log -- numbers blanked out, so no amounts are published
            print(f"Trading 212 refused {o['side']} {o['ticker']}: " + re.sub(r"\d", "#", str(res))[:200], flush=True)
        if ok:
            return True
        if str(res).startswith("NO REPLY"):
            o["unknown"] = True
            return False
        low = str(res).lower()
        if o["side"] == "BUY" and ("insufficient" in low or "funds" in low):
            # Not enough cash for the planned amount (a sale paid slightly less than its quoted value,
            # or prices moved). Buy with the cash that is ACTUALLY there, so nothing is left behind.
            try:
                summ = api.get("/equity/account/summary", wait=2)
                have = float((summ.get("cash") or {}).get("availableToTrade") or 0)
                px = o.get("gbp_price") or (abs(o["gbp"]) / abs(q) if q else 0)
                if have > 0 and px:
                    q2 = math.floor(have * 0.995 / px * 100) / 100
                    if 0 < q2 < q:
                        ok, res = api.market_order(o["ticker"], q2)
                        log.append({"side": "BUY", "ticker": o["ticker"], "qty": q2, "gbp": q2 * px, "ok": ok,
                                    "result": res if isinstance(res, str) else res.get("status")})
                        if ok:
                            return True
            except Exception:                                  # noqa: BLE001
                pass
            # still refused: try 90%, then 75% of the amount
            for f in (0.9, 0.75):
                q2 = math.floor(q * f * 100) / 100
                if q2 <= 0:
                    break
                ok, res = api.market_order(o["ticker"], q2)
                log.append({"side": o["side"], "ticker": o["ticker"], "qty": q2, "gbp": o["gbp"] * f, "ok": ok,
                            "result": res if isinstance(res, str) else res.get("status")})
                if ok:
                    return True
            return False
        if o["side"] == "SELL":
            continue                    # a smaller sale is always safe to try (it never sells more than held)
        if "precision" not in low and "quantity" not in low:
            return False                                   # a real refusal: stop, don't guess
    return False


def execute(api: T212, plan: dict, cfg: dict, approved: set[str], log: list | None = None) -> tuple[bool, list, str]:
    log = [] if log is None else log                   # shared with main, so a crash still reports what was sent
    ok, when = market_open_now()
    if not ok:
        return False, log, (f"Not sent: the US market isn't open ({when}). Nothing was traded. "
                            "The orders will be worked out again at the next run.")
    phases = [("SELL", lambda o: o["side"] == "SELL"),
              ("BUY shares", lambda o: o["side"] == "BUY" and o["ticker"].endswith("_US_EQ")),
              ("BUY funds", lambda o: o["side"] == "BUY" and not o["ticker"].endswith("_US_EQ"))]
    max_n = int(cfg.get("max_orders_per_run", 15))

    def unapproved(orders, tracker):
        return [f"{o['side']}:{o['ticker']}" for o in orders
                if f"{o['side']}:{o['ticker']}" not in approved and o["ticker"] != tracker]
    # check the WHOLE list before sending anything, so a run never stops half-way by design
    W0 = work_out(plan, read_account(api, plan), cfg)
    if not W0["orders"]:
        return True, log, "Nothing to do: the account already matches the strategy."
    extra = unapproved(W0["orders"], W0["tracker"])
    if extra:
        return False, log, ("Not sent: the orders have changed since you approved them -- "
                            + ", ".join(extra) + ". The new list comes at the next run.")
    if len(W0["orders"]) > max_n:
        return False, log, f"Not sent: {len(W0['orders'])} orders is more than the limit of {max_n}"
    refused: list = []
    for n_phase, (name, pick) in enumerate(phases):
        if n_phase:
            time.sleep(20)                                 # let Trading 212 update the cash after fills
        acct = read_account(api, plan)                    # fresh every phase
        cfg["_sold_cash"] = sum(x["gbp"] for x in log if x["ok"] and x["side"] == "SELL")
        W = work_out(plan, acct, cfg)
        bad = [c for c, r, _ in W["checks"] if r is False]
        if bad:
            return False, log, f"Stopped before '{name}': safety check failed -- " + "; ".join(bad)
        todo = [o for o in W["orders"] if pick(o)]
        if len(log) + len(todo) > max_n:
            return False, log, f"Stopped: more than {max_n} orders in one run"
        extra = unapproved(todo, W["tracker"])
        if extra:
            return False, log, "Stopped: orders you did not approve appeared -- " + ", ".join(extra)
        for o in todo:
            o["all"] = o["side"] == "SELL" and abs(o["qty"]) >= (acct["positions"].get(o["ticker"], {}).get("avail", 0) - 1e-9)
            if not send(api, o, log):
                if o.get("unknown"):             # we can't tell if it went through: stop, re-check next run
                    return False, log, (f"Stopped: Trading 212 didn't reply to {o['side']} {o['name']}, so it may or "
                                        "may not have been placed. Nothing else was sent. The next run reads the "
                                        "account afresh and works out only what is still needed.")
                if o["side"] == "SELL" and o.get("dust"):
                    continue                     # a leftover sliver that wouldn't sell: harmless, carry on
                if o["side"] == "SELL":          # a failed sale changes the cash: stop here
                    return False, log, f"Stopped: Trading 212 refused SELL {o['name']} -- see the details"
                refused.append(o["name"])        # a failed buy: carry on with the others

        if todo and name == "BUY funds" and not london_open_now():
            queued = [o["name"] for o in todo]
            if refused:
                break
            return True, log, (f"All orders placed. The {', '.join(queued)} order waits for the London market, "
                               "which is closed now -- it fills when London opens (08:00 UK).")
        if todo and not wait_for_fills(api):
            return False, log, f"Stopped after '{name}': orders were still waiting after 3 minutes"
    if refused:
        return False, log, ("Trading 212 refused to buy " + ", ".join(refused) + " (see the details). "
                            "Every other order was placed; the money for these stays as cash.")
    return True, log, "All orders placed and filled."


def exec_report(done: bool, log: list, msg: str) -> tuple[str, str, str]:
    import html as _h
    e = _h.escape
    now = pd.Timestamp.now("Europe/London").strftime("%a %d %b %Y %H:%M")
    rows = [f"| {x['side']} | `{x['ticker']}` | {abs(x['qty']):,.2f} | ≈ £{x['gbp']:,.0f} | "
            f"{'✅ ' + str(x['result']) if x['ok'] else '❌ ' + str(x['result'])} |" for x in log]
    md = (f"# Trading 212 — orders {'placed' if done else 'STOPPED'}\n\n_{now} UK time_\n\n**{msg}**\n\n"
          + ("| Order | Ticker | Shares | Value | Result |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n"
             if rows else "No orders were sent.\n"))
    col = "#1a7f37" if done else "#cf222e"
    html = (f'<div style="font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;max-width:600px;margin:0 auto;'
            f'padding:8px;font-size:16px;line-height:1.45"><div style="font-size:22px;font-weight:700;color:{col}">'
            f'Trading 212 — orders {"placed" if done else "STOPPED"}</div><div style="color:#57606a">{e(now)} UK time</div>'
            f'<p><b>{e(msg)}</b></p>'
            + "".join(f'<div style="border-left:6px solid {"#1a7f37" if x["ok"] else "#cf222e"};background:#f6f8fa;'
                      f'padding:8px 10px;margin:0 0 8px"><b>{x["side"]} {e(x["ticker"])}</b> · {abs(x["qty"]):,.2f} shares '
                      f'≈ £{x["gbp"]:,.0f}<div style="font-size:13px;color:#57606a">{e(str(x["result"]))}</div></div>'
                      for x in log) + "</div>")
    subj = (f"T212: {sum(x['ok'] for x in log)} orders placed" if done else "T212: trading STOPPED - check")
    return md, html, subj


# ---------------------------------------------------------------------------
# report + email
# ---------------------------------------------------------------------------

def switches() -> tuple[bool, bool]:
    """(trading on?, new money invested?) from the repository variables."""
    live = os.environ.get("T212_MODE", "dry-run").strip().lower() == "live"
    inv = os.environ.get("T212_INVEST_CASH", "on").strip().lower() not in ("off", "no", "false", "0")
    return live, inv


def auto_approve() -> bool:
    """T212_AUTO_APPROVE: ON = orders are placed without asking; OFF (default) = you approve each run."""
    return os.environ.get("T212_AUTO_APPROVE", "off").strip().lower() in ("on", "yes", "true", "1")


def gate_ok() -> bool:
    """With approval ON, the t212-live environment must really require your approval (checked by the workflow)."""
    return auto_approve() or os.environ.get("APPROVAL_GATE_OK", "").strip().lower() == "true"


def switch_lines() -> tuple[str, str]:
    live, inv = switches()
    t = (("**Trading: ON, automatic** — orders are placed without asking you" if auto_approve() else
          "**Trading: ON, with approval** — orders are placed only after you approve them in GitHub")
         if live else "**Trading: OFF** — dry run, nothing is sent to Trading 212")
    m = ("**New money: INVESTED** — cash in the account is put into the strategy" if inv else
         "**New money: HELD** — cash in the account is left as cash")
    return t, m


def report(plan: dict, acct: dict, W: dict, live: bool = False, run_url: str = "") -> tuple[str, str, str]:
    now = pd.Timestamp.now("Europe/London").strftime("%a %d %b %Y %H:%M")
    n = len(W["orders"])
    ok = all(c[1] is not False for c in W["checks"])
    subj = (f"T212 dry run: {n} order{'s' if n != 1 else ''} worked out - nothing sent"
            if n else "T212 dry run: no orders")
    auto = auto_approve()
    if live and n:
        subj = (f"T212: placing {n} order{'s' if n != 1 else ''} now (automatic)" if auto else
                f"T212: {n} order{'s' if n != 1 else ''} waiting for your approval")
    on, inv = switches()
    t_line, m_line = switch_lines()
    L = [f"# Trading 212 orders — {'LIVE' if on else 'DRY RUN'}\n", f"{t_line}  \n{m_line}\n",
         f"_{now} UK time. Plan of {W['as_of']}. Exchange rate £1 = ${W['rate']:.4f}. "
         + (("**These orders are being placed now, automatically.**_\n" if auto else
             "**Nothing is sent until you approve the run in GitHub.**_\n") if live and n else
            "**Nothing has been sent to Trading 212.**_\n"),
         f"**Account:** {'your real account' if acct['real'] else 'pretend new account (no API key yet)'} — "
         f"worth £{W['total']:,.0f}, £{acct['cash']:,.0f} cash.\n"]
    if n:
        L += ["| # | Order | Trading 212 ticker | Shares | ≈ £ | Why |", "|---|---|---|---|---|---|"]
        for i, o in enumerate(W["orders"], 1):
            L.append(f"| {i} | **{o['side']}** {o['name']} | `{o['ticker']}` | {abs(o['qty']):,.2f} | "
                     f"£{o['gbp']:,.0f} | {o['why']} |")
        L.append("\n_Sells first, then buys. Share counts leave a small margin so a price rise before the "
                 "order fills can't overspend; the rest goes into the tracker next day._\n")
    else:
        L.append("**No orders.** The account already matches the strategy.\n")
    L += ["### Safety checks\n", "| Check | Result | Detail |", "|---|---|---|"]
    L += [f"| {c} | {'✅' if r else '➖' if r is None else '⚠️'} | {d} |" for c, r, d in W["checks"]]
    if W["notes"]:
        L += ["\n### Notes\n"] + [f"- {x}" for x in W["notes"]]
    md = "\n".join(L) + "\n"

    import html as _h
    e = _h.escape
    f = "font-family:-apple-system,Segoe UI,Roboto,Arial,sans-serif;"
    td = "padding:7px 4px;border-bottom:1px solid #eaeef2;vertical-align:top"
    B = [f'<div style="{f}color:#1f2328;max-width:600px;margin:0 auto;padding:8px;font-size:16px;line-height:1.45">',
         f'<div style="font-size:22px;font-weight:700">Trading 212 orders — {"live" if on else "dry run"}</div>',
         f'<div style="display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 4px">'
         f'<span style="background:{"#dafbe1" if on else "#eaeef2"};color:{"#1a7f37" if on else "#57606a"};'
         f'border-radius:12px;padding:3px 10px;font-weight:700;font-size:14px">Trading: {"ON" if on else "OFF"}</span>'
         f'<span style="background:{"#dafbe1" if inv else "#fff8c5"};color:{"#1a7f37" if inv else "#9a6700"};'
         f'border-radius:12px;padding:3px 10px;font-weight:700;font-size:14px">New money: {"INVESTED" if inv else "HELD"}</span></div>',
         f'<div style="color:#57606a;margin-bottom:10px">{e(now)} · plan of {e(W["as_of"])} · £1 = ${W["rate"]:.4f}</div>',
         ('<div style="background:#fff8c5;border-radius:8px;padding:10px 12px;font-weight:700;margin-bottom:12px">'
          'Nothing has been sent to Trading 212.</div>' if not (live and n) else
          '<div style="background:#ddf4ff;border-radius:8px;padding:10px 12px;margin-bottom:12px;font-weight:700">'
          'Automatic trading: these orders are being placed now. A second email confirms what was bought.</div>'
          if auto else
          '<div style="background:#ddf4ff;border-radius:8px;padding:10px 12px;margin-bottom:12px"><b>Nothing is sent '
          'until you approve.</b> To place these orders, open the run and click <b>Review deployments → '
          f't212-live → Approve and deploy</b> while the US market is open (14:35–20:50 UK time).'
          + (f'<a href="{e(run_url)}" style="display:block;text-align:center;background:#0969da;color:#fff;'
             'text-decoration:none;border-radius:8px;padding:10px;margin-top:8px;font-weight:600">Open the run to approve</a>'
             if run_url else "") + '</div>')]
    for o in W["orders"]:
        col = "#1a7f37" if o["side"] == "BUY" else "#cf222e"
        B.append(f'<div style="border-left:6px solid {col};background:#f6f8fa;border-radius:6px;padding:10px 12px;margin:0 0 10px">'
                 f'<div style="font-size:18px;font-weight:800;color:{col}">{o["side"]} {e(o["name"])}</div>'
                 f'<div>{abs(o["qty"]):,.2f} shares of <code>{e(o["ticker"])}</code> ≈ £{o["gbp"]:,.0f}</div>'
                 f'<div style="color:#57606a;font-size:14px">{e(o["why"])}</div></div>')
    if not W["orders"]:
        B.append('<div style="background:#dafbe1;border-radius:8px;padding:12px;font-weight:700;color:#1a7f37">'
                 '✅ No orders — the account matches the strategy</div>')
    B.append('<div style="font-size:18px;font-weight:700;margin:18px 0 6px">Safety checks</div><table style="width:100%;border-collapse:collapse;font-size:14px">')
    for c, r, d in W["checks"]:
        B.append(f'<tr><td style="{td}">{"✅" if r else "➖" if r is None else "⚠️"}</td><td style="{td}">{e(c)}'
                 + (f'<div style="color:#57606a;font-size:12px">{e(d)}</div>' if d else "") + "</td></tr>")
    B.append("</table>")
    for x in W["notes"]:
        B.append(f'<div style="font-size:14px;color:#57606a;margin-top:6px">• {e(x)}</div>')
    B.append("</div>")
    if not ok:
        subj += " - check warnings"
    return md, "".join(B), subj


def gh_output(**kv):
    """Pass values to the next workflow job (never money figures)."""
    f = os.environ.get("GITHUB_OUTPUT")
    if f:
        with open(f, "a") as fh:
            for k, v in kv.items():
                fh.write(f"{k}={v}\n")


def main() -> int:
    import yaml
    cfg = yaml.safe_load(CFG.read_text()) if CFG.exists() else {}
    cfg["invest_cash"] = os.environ.get("T212_INVEST_CASH", "on") or "on"
    plan = json.loads((DOCS / "plan.json").read_text())
    live = os.environ.get("T212_MODE", "dry-run").strip().lower() == "live"
    if "--execute" in sys.argv:
        for f in ("EXEC_EMAIL.html", "EXEC_EMAIL.md", "EXEC_SUBJECT.txt"):
            (DOCS / f).unlink(missing_ok=True)
        key, sec = os.environ.get("T212_API_KEY", ""), os.environ.get("T212_API_SECRET", "")
        if not live:
            print("T212_MODE is not 'live' -- nothing sent.")
            return 0
        if not (key and sec and plan.get("strategy")):
            print("No API key or no strategy -- nothing sent.")
            return 1
        if os.environ.get("GITHUB_EVENT_NAME") == "schedule" and not market_open_now()[0]:
            # GitHub's own schedule is only a backup now (cron-job.org starts the bot on time). When
            # GitHub starts it hours late, after the market has shut, do nothing quietly: no
            # "STOPPED" email, no red cross.
            print("GitHub started this backup run outside trading hours -- nothing to do.")
            return 0
        approved = {x for x in os.environ.get("APPROVED", "").split(",") if x}
        log: list = []
        try:
            done, log, msg = execute(T212(key, sec), plan, cfg, approved, log)
            try:                                    # remember refused stock buys for the next run
                ok_t = {x["ticker"] for x in log if x["ok"]}
                bad_t = {x["ticker"] for x in log if not x["ok"] and x["side"] == "BUY"
                         and x["ticker"].endswith("_US_EQ")} - ok_t
                keep = [t for t in load_carry() if t not in ok_t]
                sold = load_sold()
                tracker_bought = any(x["ok"] and x["side"] == "BUY" and not x["ticker"].endswith("_US_EQ") for x in log)
                if done or tracker_bought:          # the sale money has gone where the plan wants it
                    sold = {}
                if not done:                        # a sale this run whose money may still be cash
                    for x in log:
                        if x["ok"] and x["side"] == "SELL" and x["ticker"].endswith("_US_EQ") and not tracker_bought:
                            sold.setdefault(x["ticker"], pd.Timestamp.now("UTC").strftime("%Y-%m-%d"))
                CARRY.write_text(json.dumps({"tickers": sorted(set(keep) | bad_t), "sold": sold}) + "\n")
            except Exception:                       # noqa: BLE001
                pass
        except Exception as e:                                # noqa: BLE001
            done = False
            msg = (f"Stopped: Trading 212 stopped answering ({type(e).__name__}). "
                   + (f"{sum(x['ok'] for x in log)} order(s) had already been placed (listed below). "
                      if log else "No orders were sent. ")
                   + "The next run reads the account afresh and works out only what is still needed.")
        md, html, subj = exec_report(done, log, msg)
        (DOCS / "EXEC_EMAIL.md").write_text(md)
        (DOCS / "EXEC_EMAIL.html").write_text(html)
        (DOCS / "EXEC_SUBJECT.txt").write_text(subj + "\n")
        with LOG.open("a") as fh:
            fh.write(json.dumps({"run": pd.Timestamp.now("UTC").isoformat(), "executed": done,
                                 "sent": [{"side": x["side"], "ticker": x["ticker"], "ok": x["ok"]} for x in log],
                                 "message": msg}) + "\n")
        print(f"{'DONE' if done else 'STOPPED'}: {msg} ({sum(x['ok'] for x in log)} orders accepted)")
        return 0 if done else 1
    for f in ("ORDERS_EMAIL.html", "ORDERS_EMAIL.md", "ORDERS_SUBJECT.txt"):
        (DOCS / f).unlink(missing_ok=True)
    if not plan.get("strategy"):
        (DOCS / "ORDERS.md").write_text("# Trading 212 orders\n\nNo strategy in last night's plan; nothing worked out.\n")
        return 0
    key, sec = os.environ.get("T212_API_KEY", ""), os.environ.get("T212_API_SECRET", "")
    api = T212(key, sec) if key and sec else None
    acct = read_account(api, plan)
    W = work_out(plan, acct, cfg)
    if live and not auto_approve() and not gate_ok():
        W["checks"].append(("Approval step set up (environment t212-live requires your approval)", False,
                            "no required reviewer found -- trading is blocked until it is set up, "
                            "or set T212_AUTO_APPROVE to ON"))
    run_url = (f"{os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/"
               f"{os.environ.get('GITHUB_REPOSITORY', '')}/actions/runs/{os.environ.get('GITHUB_RUN_ID', '')}"
               if os.environ.get("GITHUB_RUN_ID") else "")
    md, html, subj = report(plan, acct, W, live and acct["real"], run_url)
    # Your real account (money, share counts) is NEVER written to the repository or
    # the run log: a public repo and its run logs can be read by anyone. It goes
    # only to your email. With no key (pretend account) the full page is published.
    if acct["real"]:
        pub = (f"# Trading 212 orders — {'LIVE' if live else 'DRY RUN'}\n\n" + "  \n".join(switch_lines()) + "\n\n"
               f"_{pd.Timestamp.now('Europe/London').strftime('%a %d %b %Y %H:%M')} UK time. Plan of {W['as_of']}._\n\n"
               "Your real account was read. Its figures are sent only by email and are not published here.\n\n"
               + (f"**{len(W['orders'])} order(s) worked out** — see your email.\n" if W["orders"] else
                  "**No orders.** The account already matches the strategy.\n")
               + "\n| Check | Result |\n|---|---|\n"
               + "".join(f"| {c} | {'✅' if r else '➖' if r is None else '⚠️'} |\n" for c, r, _ in W["checks"]))
    else:
        pub = md
    (DOCS / "ORDERS.md").write_text(pub)
    LOG.parent.mkdir(parents=True, exist_ok=True)
    sig = sorted((o["side"], o["ticker"]) for o in W["orders"])
    prev = None
    if LOG.exists():
        rows = [json.loads(x) for x in LOG.read_text().splitlines() if x.strip()]
        if rows:
            prev = sorted((o["side"], o["ticker"]) for o in rows[-1].get("orders", []))
    changed = sig != prev
    with LOG.open("a") as fh:
        fh.write(json.dumps({"run": pd.Timestamp.now("UTC").isoformat(), "plan": W["as_of"],
                             "real_account": acct["real"],
                             "total": None if acct["real"] else round(W["total"], 2),
                             "orders": [{"side": o["side"], "ticker": o["ticker"]} if acct["real"] else
                                        {k: (round(v, 4) if isinstance(v, float) else v) for k, v in o.items()}
                                        for o in W["orders"]],
                             "checks_ok": all(c[1] is not False for c in W["checks"])}) + "\n")
    checks_ok = all(c[1] is not False for c in W["checks"])
    can_trade = live and acct["real"] and checks_ok and bool(W["orders"])
    gh_output(has_orders=str(bool(W["orders"])).lower(), checks_ok=str(checks_ok).lower(),
              trade=str(can_trade).lower(),
              approved=",".join(f"{o['side']}:{o['ticker']}" for o in W["orders"]))
    # email when the orders change or a check fails; in live mode, whenever orders wait for approval
    if (W["orders"] and (changed or can_trade)) or not checks_ok:
        (DOCS / "ORDERS_EMAIL.md").write_text(md)
        (DOCS / "ORDERS_EMAIL.html").write_text(html)
        (DOCS / "ORDERS_SUBJECT.txt").write_text(subj + "\n")
    print(pub)                              # run logs of a public repo are public too
    return 0


if __name__ == "__main__":
    sys.exit(main())
