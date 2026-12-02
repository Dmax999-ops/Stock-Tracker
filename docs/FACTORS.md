# What predicts which stocks do best? — every score tested side by side

_Generated 2026-12-02 05:32 UTC. 790 stocks ever in the S&P 500 (170 from the delisted archive), 1997-02-03 → 2026-12-01. Only stocks in the S&P 500 on each date. 'random' is the control: a score that does no better than it predicts nothing._

**Bar:** t ≥ 3 overall and t ≥ 2 in BOTH halves, and the commit-rules portfolio beats the S&P 500 by 1%/yr after HL costs in both halves.

## 1. Did the score predict the next month / year?

| Score (years tested; halves split at) | Rank corr. (1m) | t (all) | t first half | t second half | Top 10% next 12m | Bottom 10% | Average stock | Verdict |
|---|---|---|---|---|---|---|---|---|
| reversal_1m (1997–2026; 2012) | +0.025 | +2.9 | +2.7 | +1.5 | +14.2% | +14.9% | +12.9% | no |
| random (1997–2026; 2012) | +0.004 | +1.5 | +0.7 | +1.5 | +13.2% | +13.1% | +12.9% | no |
| quality_value (2010–2026; 2018) | +0.010 | +1.2 | +1.2 | +0.6 | +17.0% | +16.1% | +15.3% | no |
| quality_momentum (2010–2026; 2018) | +0.015 | +1.2 | +1.6 | +0.3 | +16.2% | +15.1% | +15.3% | no |
| gross_profitability (2010–2026; 2018) | +0.011 | +1.1 | +1.4 | +0.4 | +13.7% | +12.6% | +15.3% | no |
| mom_12_1_riskadj (1997–2026; 2012) | +0.009 | +0.9 | +0.9 | +0.2 | +11.8% | +12.2% | +12.9% | no |
| fcf_yield (2010–2026; 2018) | +0.008 | +0.8 | +0.3 | +0.7 | +16.5% | +14.8% | +14.6% | no |
| roa (2010–2026; 2018) | +0.008 | +0.8 | +0.6 | +0.6 | +16.3% | +16.1% | +14.5% | no |
| earnings_yield (2010–2026; 2018) | +0.007 | +0.7 | -0.6 | +1.4 | +14.3% | +17.9% | +14.5% | no |
| earnings_reaction (2004–2026; 2015) | +0.003 | +0.7 | +0.9 | +0.0 | +14.1% | +14.2% | +13.1% | no |
| rise_weak_peers (1997–2026; 2012) | +0.005 | +0.7 | -0.5 | +1.6 | +16.8% | +12.0% | +12.9% | no |
| mom_12_1 (1997–2026; 2012) | +0.007 | +0.6 | +0.6 | +0.1 | +13.3% | +16.0% | +12.9% | no |
| low_accruals (2010–2026; 2018) | +0.004 | +0.5 | +1.0 | -0.5 | +18.7% | +15.4% | +14.5% | no |
| low_asset_growth (2010–2026; 2018) | +0.003 | +0.5 | +0.5 | +0.1 | +15.7% | +13.8% | +14.6% | no |
| value_momentum (2010–2026; 2018) | +0.004 | +0.4 | +0.1 | +0.6 | +13.2% | +16.4% | +14.5% | no |
| rise_weak_sector_LABELS (1997–2026; 2012) | +0.002 | +0.3 | -0.3 | +0.9 | +18.8% | +13.8% | +14.6% | no |
| mom_6_1 (1997–2026; 2012) | -0.002 | -0.2 | -0.4 | -0.0 | +13.6% | +14.7% | +12.9% | no |
| low_vol (1997–2026; 2012) | -0.003 | -0.2 | -0.0 | -0.5 | +10.9% | +19.4% | +12.9% | no |
| smooth_mom (1997–2026; 2012) | -0.004 | -0.4 | -0.4 | -0.3 | +11.9% | +15.0% | +12.9% | no |
| rise3m_weak_peers (1997–2026; 2012) | -0.004 | -0.5 | -0.8 | +0.2 | +14.7% | +14.5% | +12.9% | no |
| book_to_market (2010–2026; 2018) | -0.007 | -0.6 | -1.1 | -0.1 | +15.6% | +16.9% | +14.5% | no |
| near_52w_high (1997–2026; 2012) | -0.011 | -0.9 | -0.7 | -0.7 | +10.9% | +16.0% | +12.9% | no |
| trend_200 (1997–2026; 2012) | -0.012 | -1.1 | -1.2 | -0.5 | +13.7% | +15.1% | +12.9% | no |
| mom_3 (1997–2026; 2012) | -0.020 | -2.0 | -1.6 | -1.2 | +14.8% | +14.8% | +12.9% | no |

## 2. £10,000 run by commit rules — no calendar, trade only on strong evidence

Money waits in an S&P 500 tracker. A stock is bought only when it has been in the top 5% on the score for 3 weekly checks in a row (up to 10 stocks), and sold only when it has fallen into the bottom half on 3 weekly checks in a row.

| Score | £ after HL costs | £ with no costs | S&P 500 £ | Yearly (costs) | S&P yearly | Worst fall | S&P worst | Trades / year | Typical hold | First half vs S&P | Second half vs S&P | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rise_weak_sector_LABELS (1997–2026; 2012) | £351,257 | £700,882 | £151,592 | +12.7% | +9.6% | -72% | -55% | 23.4 | 239 days | +1.5%/yr | +5.0%/yr | no |
| trend_200 (1997–2026; 2012) | £239,241 | £509,749 | £151,592 | +11.2% | +9.6% | -63% | -55% | 16.8 | 231 days | -1.2%/yr | +5.0%/yr | no |
| mom_3 (1997–2026; 2012) | £170,054 | £722,630 | £151,592 | +10.0% | +9.6% | -56% | -55% | 32.6 | 115 days | +2.4%/yr | -1.8%/yr | no |
| low_accruals (2010–2026; 2018) | £154,315 | £194,395 | £88,725 | +17.7% | +13.9% | -37% | -29% | 3.9 | 731 days | +6.9%/yr | +0.8%/yr | no |
| roa (2010–2026; 2018) | £149,913 | £157,762 | £88,725 | +17.5% | +13.9% | -31% | -29% | 1.6 | 1561 days | +0.9%/yr | +6.5%/yr | no |
| low_vol (1997–2026; 2012) | £136,074 | £177,526 | £151,592 | +9.2% | +9.6% | -36% | -55% | 1.4 | 2036 days | +3.8%/yr | -4.6%/yr | no |
| random (1997–2026; 2012) | £129,440 | £154,276 | £151,592 | +9.0% | +9.6% | -53% | -55% | 4.1 | 72 days | -0.4%/yr | -0.8%/yr | no |
| low_asset_growth (2010–2026; 2018) | £103,911 | £126,589 | £88,725 | +15.0% | +13.9% | -37% | -29% | 6.9 | 724 days | -0.3%/yr | +2.8%/yr | no |
| gross_profitability (2010–2026; 2018) | £81,976 | £83,826 | £88,725 | +13.4% | +13.9% | -29% | -29% | 0.7 | 775 days | +3.5%/yr | -4.5%/yr | no |
| quality_value (2010–2026; 2018) | £79,592 | £81,833 | £88,725 | +13.2% | +13.9% | -28% | -29% | 0.9 | 2181 days | +2.6%/yr | -4.1%/yr | no |
| rise_weak_peers (1997–2026; 2012) | £77,331 | £321,836 | £151,592 | +7.1% | +9.6% | -73% | -55% | 23.2 | 210 days | +2.1%/yr | -7.3%/yr | no |
| mom_12_1_riskadj (1997–2026; 2012) | £74,571 | £114,235 | £151,592 | +7.0% | +9.6% | -63% | -55% | 14.9 | 322 days | -1.2%/yr | -4.0%/yr | no |
| mom_12_1 (1997–2026; 2012) | £69,597 | £200,076 | £151,592 | +6.7% | +9.6% | -68% | -55% | 12.0 | 318 days | -4.5%/yr | -1.1%/yr | no |
| mom_6_1 (1997–2026; 2012) | £63,958 | £189,368 | £151,592 | +6.4% | +9.6% | -73% | -55% | 21.9 | 173 days | -5.5%/yr | -0.4%/yr | no |
| earnings_yield (2010–2026; 2018) | £54,931 | £57,206 | £88,725 | +10.7% | +13.9% | -50% | -29% | 5.2 | 558 days | -4.4%/yr | -2.0%/yr | no |
| quality_momentum (2010–2026; 2018) | £51,718 | £65,368 | £88,725 | +10.3% | +13.9% | -36% | -29% | 2.5 | 855 days | -0.6%/yr | -6.5%/yr | no |
| fcf_yield (2010–2026; 2018) | £51,605 | £58,587 | £88,725 | +10.3% | +13.9% | -33% | -29% | 2.6 | 529 days | -5.0%/yr | -2.2%/yr | no |
| book_to_market (2010–2026; 2018) | £50,528 | £53,258 | £88,725 | +10.2% | +13.9% | -47% | -29% | 1.1 | 1420 days | -3.4%/yr | -4.0%/yr | no |
| value_momentum (2010–2026; 2018) | £40,787 | £48,531 | £88,725 | +8.8% | +13.9% | -49% | -29% | 8.8 | 485 days | -6.7%/yr | -3.5%/yr | no |
| smooth_mom (1997–2026; 2012) | £40,270 | £89,715 | £151,592 | +4.8% | +9.6% | -62% | -55% | 14.4 | 297 days | -2.8%/yr | -6.8%/yr | no |
| near_52w_high (1997–2026; 2012) | £37,067 | £66,057 | £151,592 | +4.5% | +9.6% | -39% | -55% | 9.3 | 195 days | -0.8%/yr | -9.4%/yr | no |
| earnings_reaction (2004–2026; 2015) | £18,287 | £156,883 | £97,475 | +2.8% | +10.9% | -68% | -54% | 40.6 | 123 days | -9.0%/yr | -7.1%/yr | no |
| rise3m_weak_peers (1997–2026; 2012) | £1,565 | £108,117 | £151,592 | -6.0% | +9.6% | -91% | -55% | 34.2 | 123 days | -9.1%/yr | -22.2%/yr | no |
| reversal_1m (1997–2026; 2012) | £21 | £604,347 | £151,592 | -18.7% | +9.6% | -100% | -55% | 28.9 | 57 days | -34.9%/yr | -20.1%/yr | no |

## 2b. The same stock picks + the MARKET SWITCH

Identical rules, plus the one timing rule that held up on 1927–1999 data it had never seen: when the S&P 500 closes below its 200-day average 3 days running, everything moves to a bond fund; it goes back in after 3 closes above. **Beats buy-and-hold** means: +1%/yr or more in BOTH halves after HL costs, AND a smaller worst fall than the S&P 500. Compare every row with the first two: a score only adds value if it beats 'random picks + switch'.

| Score | £ after HL costs | S&P 500 £ | Yearly | S&P yearly | Worst fall | S&P worst | First half vs S&P | Second half vs S&P | Trades / yr | Beats buy-and-hold? | Picks add value vs random + switch? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| *S&P tracker + switch, no stocks* | £171,755 | £151,592 | +10.0% | +9.6% | -21% | -55% | +4.1%/yr | -3.9%/yr | 4.9 | — | — |
| rise_weak_sector_LABELS (1997–2026; 2012) | £521,756 | £151,592 | +14.2% | +9.6% | -44% | -55% | +9.2%/yr | -0.0%/yr | 35.1 | no | yes, +4.7%/yr |
| mom_6_1 (1997–2026; 2012) | £395,669 | £151,592 | +13.1% | +9.6% | -35% | -55% | +6.5%/yr | +0.5%/yr | 43.0 | no | yes, +3.6%/yr |
| mom_12_1 (1997–2026; 2012) | £249,688 | £151,592 | +11.4% | +9.6% | -49% | -55% | +7.8%/yr | -4.2%/yr | 33.1 | no | yes, +1.9%/yr |
| trend_200 (1997–2026; 2012) | £188,385 | £151,592 | +10.3% | +9.6% | -48% | -55% | +3.0%/yr | -1.5%/yr | 38.1 | no | no, +0.9%/yr |
| random (1997–2026; 2012) | £149,149 | £151,592 | +9.5% | +9.6% | -21% | -55% | +4.2%/yr | -4.5%/yr | 8.2 | no | — |
| rise_weak_peers (1997–2026; 2012) | £139,367 | £151,592 | +9.2% | +9.6% | -51% | -55% | +5.7%/yr | -6.5%/yr | 42.3 | no | no, -0.3%/yr |
| mom_12_1_riskadj (1997–2026; 2012) | £106,695 | £151,592 | +8.3% | +9.6% | -46% | -55% | +5.6%/yr | -8.2%/yr | 34.4 | no | no, -1.2%/yr |
| mom_3 (1997–2026; 2012) | £81,443 | £151,592 | +7.3% | +9.6% | -45% | -55% | +3.5%/yr | -8.2%/yr | 50.6 | no | no, -2.2%/yr |
| near_52w_high (1997–2026; 2012) | £74,334 | £151,592 | +7.0% | +9.6% | -24% | -55% | +1.0%/yr | -6.3%/yr | 20.5 | no | no, -2.5%/yr |
| smooth_mom (1997–2026; 2012) | £56,896 | £151,592 | +6.0% | +9.6% | -40% | -55% | +2.1%/yr | -9.4%/yr | 22.8 | no | no, -3.5%/yr |
| low_vol (1997–2026; 2012) | £50,656 | £151,592 | +5.6% | +9.6% | -38% | -55% | +1.0%/yr | -9.0%/yr | 28.6 | no | no, -3.9%/yr |
| low_accruals (2010–2026; 2018) | £47,415 | £88,725 | +9.7% | +13.9% | -33% | -29% | -5.9%/yr | -2.6%/yr | 27.7 | no | no, +0.3%/yr |
| quality_value (2010–2026; 2018) | £27,867 | £88,725 | +6.3% | +13.9% | -34% | -29% | -6.7%/yr | -8.6%/yr | 24.5 | no | no, -3.2%/yr |
| rise3m_weak_peers (1997–2026; 2012) | £25,232 | £151,592 | +3.1% | +9.6% | -47% | -55% | +2.4%/yr | -15.2%/yr | 48.6 | no | no, -6.3%/yr |
| low_asset_growth (2010–2026; 2018) | £24,340 | £88,725 | +5.5% | +13.9% | -43% | -29% | -10.7%/yr | -5.9%/yr | 30.6 | no | no, -4.0%/yr |
| quality_momentum (2010–2026; 2018) | £23,856 | £88,725 | +5.3% | +13.9% | -27% | -29% | -7.1%/yr | -10.1%/yr | 22.9 | no | no, -4.2%/yr |
| book_to_market (2010–2026; 2018) | £23,842 | £88,725 | +5.3% | +13.9% | -50% | -29% | -11.8%/yr | -5.3%/yr | 26.4 | no | no, -4.2%/yr |
| fcf_yield (2010–2026; 2018) | £22,224 | £88,725 | +4.9% | +13.9% | -49% | -29% | -14.0%/yr | -3.6%/yr | 27.8 | no | no, -4.6%/yr |
| roa (2010–2026; 2018) | £19,976 | £88,725 | +4.2% | +13.9% | -33% | -29% | -6.9%/yr | -12.4%/yr | 26.4 | no | no, -5.3%/yr |
| gross_profitability (2010–2026; 2018) | £17,933 | £88,725 | +3.5% | +13.9% | -37% | -29% | -7.4%/yr | -13.3%/yr | 24.2 | no | no, -5.9%/yr |
| earnings_yield (2010–2026; 2018) | £11,985 | £88,725 | +1.1% | +13.9% | -50% | -29% | -12.7%/yr | -12.9%/yr | 31.0 | no | no, -8.4%/yr |
| earnings_reaction (2004–2026; 2015) | £7,700 | £97,475 | -1.2% | +10.9% | -57% | -54% | -11.1%/yr | -13.0%/yr | 53.3 | no | no, -10.7%/yr |
| value_momentum (2010–2026; 2018) | £5,162 | £88,725 | -3.9% | +13.9% | -57% | -29% | -17.6%/yr | -18.0%/yr | 30.6 | no | no, -13.4%/yr |
| reversal_1m (1997–2026; 2012) | £0 | £151,592 | -100.0% | +9.6% | -100% | -55% | -13.4%/yr | -114.2%/yr | 47.4 | no | no, -109.5%/yr |

## 3a. Sanity check of the 'no costs' column

Several scores that predict nothing show millions of pounds with no costs. That is not believable, so here is where each no-cost result came from. A one-day price move of more than 50% on a large company is usually bad data from Yahoo.

| Score | £ no costs | Best 3 trades | Share of profit from them | Holdings with a >50% one-day move |
|---|---|---|---|---|
| mom_3 | £722,630 | WDC +507% (2025-08), NVDA +316% (2023-05), MRNA +76% (2026-09) | 57% | 9: UIS 1999-07-21, EP 2001-02-12, KMG 2002-04-01, EP 2003-04-25, EP 2006-02-17, EP 2007-02-16 |
| rise_weak_sector_LABELS | £700,882 | CEG +112% (2023-11), META +135% (2023-01), NRG +84% (2023-11) | 21% | 4: FITB 2008-07-30, STT 2008-03-14, MS 2008-04-07, OKE 2019-12-23 |
| reversal_1m | £604,347 | SMCI +46% (2025-09), JWN +95% (2020-06), CHTR +30% (2026-10) | 10% | 40: MCIC 1997-12-09, EP 2000-05-11, CTXS 2000-04-19, GRA 2000-09-19, BVSN 2000-12-28, AMCC 2001-03-06 |
| trend_200 | £509,749 | STX +237% (2025-08), WDC +158% (2025-11), NVDA +285% (2023-05) | 46% | 8: EP 2000-11-14, KMG 2002-07-10, EP 2003-06-02, EP 2006-08-10, JNY 2008-09-25, EP 2009-03-26 |
| rise_weak_peers | £321,836 | APA +75% (2025-09), WELL +96% (2023-10), CMA +86% (2023-07) | 21% | 5: PTC 1998-05-19, MBI 2008-02-29, WMB 2016-02-02, OKE 2019-09-13, CAM 2015-12-24 |
| mom_12_1 | £200,076 | GE +278% (2023-05), NVDA +245% (2023-12), AXON +204% (2023-06) | 33% | 10: UIS 1998-02-13, AAPL 1999-12-10, THC 2001-02-27, KMG 2002-10-31, CF 2008-09-11, THC 2008-10-02 |
| low_accruals | £194,395 | AMZN +3903% (2010-03), FANG +169% (2021-06), LYV +136% (2023-02) | 44% | 3: NBR 2010-03-15, OXY 2015-03-17, PARA 2025-02-24 |
| mom_6_1 | £189,368 | NVDA +436% (2023-04), PLTR +111% (2024-12), NVDA +289% (2016-10) | 42% | 9: EP 2000-12-20, KMG 2002-05-20, EP 2003-06-02, EP 2004-08-24, EP 2006-06-14, THC 2008-04-14 |
| low_vol | £177,526 | NEE +2177% (1997-02), RSG +210% (2019-08), DTE +1800% (1997-02) | 40% | 1: PARA 2023-10-24 |
| roa | £157,762 | NVDA +2446% (2018-03), MA +2793% (2010-03), PM +666% (2010-03) | 84% | 0 |
| earnings_reaction | £156,883 | STX +127% (2026-02), TER +92% (2025-11), DELL +72% (2026-04) | 28% | 1: HBAN 2008-08-04 |
| random | £154,276 | GOOGL +30% (2024-12), APH +44% (2022-12), AZO +22% (2024-01) | 60% | 0 |
| low_asset_growth | £126,589 | HWM +764% (2021-03), GE +479% (2022-03), DD +289% (2020-03) | 71% | 2: DVN 2019-03-14, PARA 2023-09-08 |
| mom_12_1_riskadj | £114,235 | NVDA +189% (2024-01), MU +99% (2026-04), AXON +204% (2023-06) | 32% | 5: UIS 1998-03-09, AAPL 1999-12-03, TMUS 2011-04-11, NFLX 2011-02-18, CAM 2016-03-16 |
| rise3m_weak_peers | £108,117 | T +94% (2023-11), PM +73% (2024-06), NFLX +165% (2012-11) | 24% | 9: EP 2007-02-02, JNS 2008-06-10, SOV 2008-08-20, JNY 2008-06-10, FHN 2008-09-25, EP 2009-03-26 |
| smooth_mom | £89,715 | GE +184% (2023-07), MSFT +209% (2018-02), NVDA +138% (2023-09) | 48% | 2: AAPL 2000-03-29, PARA 2022-12-29 |
| gross_profitability | £83,826 | SHW +1846% (2010-03), UNH +1309% (2010-03), FAST +1205% (2010-07) | 64% | 1: NFLX 2011-01-04 |
| quality_value | £81,833 | GWW +1650% (2010-03), UNH +1309% (2010-03), WMT +878% (2010-04) | 59% | 0 |
| near_52w_high | £66,057 | FRX +120% (2013-06), CSX +67% (2016-09), HRL +114% (2010-02) | 34% | 1: CSR 1998-08-20 |
| quality_momentum | £65,368 | SBUX +1130% (2010-03), FAST +1154% (2010-06), UNH +930% (2011-11) | 62% | 1: NFLX 2011-04-07 |
| fcf_yield | £58,587 | APA +168% (2025-03), UAL +148% (2024-03), ETR +317% (2013-03) | 42% | 1: LUMN 2021-03-02 |
| earnings_yield | £57,206 | PHM +620% (2014-03), UNM +244% (2021-03), AN +276% (2013-11) | 49% | 1: FMC 2025-02-24 |
| book_to_market | £53,258 | HIG +602% (2010-03), CNX +316% (2015-10), RF +498% (2010-03) | 47% | 2: PCG 2010-03-15, GNW 2010-03-15 |
| value_momentum | £48,531 | WDC +321% (2025-08), LEN +380% (2020-03), PHM +206% (2020-03) | 51% | 0 |

## 3. Where the money came from — was it a rule, or a few lucky stocks?

For every score whose commit portfolio ended ahead of the S&P 500 (after costs): its five best trades, and how much of all its trading profit came from just three stocks. If three trades are most of the profit, the 'rule' is really a few lucky holdings, and it would not repeat. A price jump of more than 100% in one day is flagged as a possible data error.

**rise_weak_sector_LABELS** — trading profit £381,174; 19% of it from the best three trades. Possible data errors: FITB 2008-07-30, STT 2008-03-14, OKE 2019-02-15

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| CEG | 2023-11-14 | 2024-10-22 | +112% | £25,954 |
| META | 2023-01-23 | 2023-11-14 | +135% | £25,739 |
| NRG | 2023-11-14 | 2024-10-22 | +84% | £19,406 |
| APA | 2026-02-10 | 2026-04-30 | +49% | £17,470 |
| HAL | 2020-04-13 | 2021-04-01 | +182% | £17,133 |

**trend_200** — trading profit £252,598; 42% of it from the best three trades. Possible data errors: EP 2000-11-14, KMG 2002-07-10, EP 2003-06-02, EP 2006-08-10, JNY 2008-09-25, EP 2009-03-26, DISCK 2021-03-04

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| STX | 2025-08-26 | 2026-11-11 | +237% | £44,094 |
| WDC | 2025-11-19 | 2026-10-28 | +158% | £30,954 |
| NVDA | 2023-05-24 | 2025-03-19 | +285% | £30,903 |
| PLTR | 2024-11-19 | 2026-02-10 | +122% | £19,975 |
| NVDA | 2016-03-31 | 2018-11-02 | +510% | £18,277 |

**mom_3** — trading profit £205,633; 44% of it from the best three trades. Possible data errors: UIS 1999-07-21, EP 2001-02-12, KMG 2002-04-01, EP 2003-04-25, EP 2006-04-10, EP 2007-02-16, EP 2009-04-02, TMUS 2010-06-04

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| WDC | 2025-08-26 | 2026-09-09 | +507% | £52,654 |
| NVDA | 2023-05-03 | 2024-09-17 | +316% | £23,349 |
| MRNA | 2026-09-09 | still held | +76% | £13,621 |
| NVDA | 2015-10-14 | 2017-04-11 | +264% | £13,235 |
| PLTR | 2024-12-26 | 2026-01-20 | +105% | £10,474 |

**low_accruals** — trading profit £135,723; 49% of it from the best three trades. Possible data errors: MUR 2016-02-29, NBR 2010-03-15, OXY 2015-03-17, PARA 2025-02-24

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| AMZN | 2010-03-15 | still held | +3903% | £39,590 |
| FANG | 2021-06-17 | still held | +169% | £13,735 |
| CMG | 2017-03-10 | still held | +370% | £12,883 |
| LYV | 2023-02-09 | still held | +136% | £12,692 |
| MMM | 2024-03-01 | 2025-02-24 | +94% | £12,135 |

**roa** — trading profit £135,812; 84% of it from the best three trades. No suspect price jumps.

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| NVDA | 2018-03-15 | still held | +2446% | £79,593 |
| MA | 2010-03-15 | still held | +2793% | £28,328 |
| PM | 2010-03-15 | still held | +666% | £6,752 |
| WAT | 2010-05-18 | still held | +593% | £5,388 |
| MCO | 2010-03-15 | 2017-08-09 | +399% | £4,045 |

**low_asset_growth** — trading profit £92,788; 69% of it from the best three trades. Possible data errors: DVN 2019-03-14, PARA 2023-09-08

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| HWM | 2021-03-16 | 2026-03-02 | +764% | £33,296 |
| GE | 2022-03-04 | 2026-02-13 | +479% | £24,054 |
| DD | 2020-03-11 | still held | +289% | £7,023 |
| QCOM | 2019-03-07 | 2020-11-24 | +183% | £4,982 |
| BAX | 2026-03-09 | still held | +44% | £4,238 |


**Result:** No score cleared the bar. None told you reliably, in advance, which S&P 500 stocks would do best.

---
_Known bias: most bankrupt or taken-over companies have no Yahoo prices; those in the delisted archive are included. That flatters every score equally, so it does not change which score ranks best — but it flatters the £ figures._
