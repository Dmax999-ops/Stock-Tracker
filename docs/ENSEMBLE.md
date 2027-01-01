# All the evidence at once — a stock picker that learns, tested only on unseen years

_Generated 2027-01-01 19:20 UTC. 791 stocks ever in the S&P 500, 2003-01-02 → 2026-12-31, halves split at 2015-01-02. Every prediction for year Y uses weights fitted only on outcomes known before Y. 24 patterns combined._

## Verdict: **DOES NOT PASS**

Combining every pattern still did not reliably pick next year's winners.

## Did it predict?

Rank correlation with the next month: -0.001 (t = -0.1; first half t = -1.0, second half t = +0.8). Stocks it ranked in the top tenth went on to make **+13.4%** over the next 12 months; the bottom tenth +15.0%; the average stock +13.7%.

## £10,000 under the commit rules, after HL costs

| | £ | Yearly | Worst fall | First half vs S&P | Second half vs S&P |
|---|---|---|---|---|---|
| Ensemble picker | **£23,589** | +3.6% | -80% | -9.7%/yr | -5.0%/yr |
| S&P 500 | £124,813 | +11.1% | -55% | | |

15.1 trades a year, typical hold 181 days. Best trades: NTAP +92% (2025-11), AMZN +119% (2007-01), MTG +122% (2008-03), HSY +117% (2017-05), NTAP +101% (2019-11)

## What the model learned makes a winner (weights, latest year vs first year)

Positive = more of this, more likely a winner. The model re-learns every year; a pattern it keeps the same sign on year after year is a real tendency, one that flips is noise.

| Pattern | First year | Latest year | Same sign in … |
|---|---|---|---|
| Book value / market value | +0.000 | -0.075 | 15 of 24 years |
| How far above its 12-month low | -0.009 | +0.070 | 21 of 24 years |
| Daily swings, last 6 months | -0.103 | -0.069 | 24 of 24 years |
| Moves with the market (beta) | +0.043 | +0.050 | 24 of 24 years |
| % above the 200-day average | +0.087 | -0.043 | 16 of 24 years |
| Return over the past year (skipping last month) | -0.020 | -0.038 | 18 of 24 years |
| Free cash flow / market value | +0.000 | +0.033 | 14 of 24 years |
| Made a new 12-month high in the last 20 days | +0.004 | +0.028 | 24 of 24 years |
| Sales growth, last reported year | +0.000 | +0.023 | 12 of 24 years |
| Net profit / assets | +0.000 | -0.022 | 9 of 24 years |
| Gross profit / assets | +0.000 | +0.020 | 14 of 24 years |
| Earnings / market value | +0.000 | +0.020 | 13 of 24 years |
| rise_weak_peers | -0.005 | +0.019 | 22 of 24 years |
| Balance-sheet growth, last year | +0.000 | -0.016 | 11 of 24 years |
| Return over the past month | +0.003 | -0.015 | 23 of 24 years |
| Trading volume, last month vs last year | -0.024 | +0.011 | 15 of 24 years |
| Company size (market value) | +0.000 | +0.007 | 14 of 24 years |
| Move vs S&P on last results (within 3 months) | +0.000 | +0.007 | 18 of 24 years |
| RSI (14-day) | -0.002 | -0.004 | 17 of 24 years |
| 50-day average above the 200-day | -0.036 | +0.004 | 21 of 24 years |
| Return over the past 3 months | +0.016 | -0.003 | 21 of 24 years |
| Biggest single-day jump last month | -0.003 | +0.003 | 20 of 24 years |
| How close to its 12-month high | -0.043 | -0.002 | 23 of 24 years |
| Profit NOT backed by cash (accruals) | +0.000 | -0.002 | 15 of 24 years |
