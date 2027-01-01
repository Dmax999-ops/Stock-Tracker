# What predicts which stocks do best? — every score tested side by side

_Generated 2027-01-01 16:29 UTC. 791 stocks ever in the S&P 500 (171 from the delisted archive), 1997-02-03 → 2026-12-31. Only stocks in the S&P 500 on each date. 'random' is the control: a score that does no better than it predicts nothing._

**Bar:** t ≥ 3 overall and t ≥ 2 in BOTH halves, and the commit-rules portfolio beats the S&P 500 by 1%/yr after HL costs in both halves.

## 1. Did the score predict the next month / year?

| Score (years tested; halves split at) | Rank corr. (1m) | t (all) | t first half | t second half | Top 10% next 12m | Bottom 10% | Average stock | Verdict |
|---|---|---|---|---|---|---|---|---|
| reversal_1m (1997–2026; 2012) | +0.025 | +2.9 | +2.8 | +1.4 | +14.3% | +14.8% | +13.0% | no |
| quality_momentum (2010–2026; 2018) | +0.015 | +1.2 | +1.6 | +0.4 | +16.2% | +15.2% | +15.4% | no |
| gross_profitability (2010–2026; 2018) | +0.011 | +1.1 | +1.3 | +0.5 | +13.7% | +12.5% | +15.4% | no |
| quality_value (2010–2026; 2018) | +0.009 | +1.1 | +1.1 | +0.5 | +17.0% | +16.3% | +15.3% | no |
| mom_12_1_riskadj (1997–2026; 2012) | +0.009 | +0.9 | +0.9 | +0.2 | +11.8% | +12.2% | +12.9% | no |
| roa (2010–2026; 2018) | +0.008 | +0.8 | +0.5 | +0.8 | +16.4% | +16.4% | +14.6% | no |
| earnings_reaction (2004–2026; 2015) | +0.004 | +0.8 | +1.0 | +0.2 | +14.2% | +14.3% | +13.2% | no |
| rise_weak_peers (1997–2026; 2012) | +0.005 | +0.7 | -0.6 | +1.7 | +16.6% | +12.1% | +12.9% | no |
| fcf_yield (2010–2026; 2018) | +0.007 | +0.7 | +0.3 | +0.5 | +16.5% | +15.1% | +14.6% | no |
| low_accruals (2010–2026; 2018) | +0.004 | +0.7 | +1.1 | -0.3 | +18.7% | +15.4% | +14.6% | no |
| mom_12_1 (1997–2026; 2012) | +0.007 | +0.6 | +0.6 | +0.1 | +13.3% | +16.0% | +12.9% | no |
| earnings_yield (2010–2026; 2018) | +0.006 | +0.6 | -0.6 | +1.3 | +14.3% | +18.2% | +14.6% | no |
| rise_weak_sector_LABELS (1997–2026; 2012) | +0.004 | +0.5 | -0.6 | +1.4 | +18.6% | +13.8% | +14.6% | no |
| low_asset_growth (2010–2026; 2018) | +0.003 | +0.3 | +0.5 | -0.1 | +15.9% | +13.9% | +14.6% | no |
| value_momentum (2010–2026; 2018) | +0.003 | +0.3 | +0.1 | +0.5 | +13.2% | +16.6% | +14.6% | no |
| random (1997–2026; 2012) | -0.000 | -0.1 | +0.1 | -0.2 | +12.6% | +12.8% | +13.0% | no |
| mom_6_1 (1997–2026; 2012) | -0.002 | -0.1 | -0.4 | +0.1 | +13.6% | +14.6% | +12.9% | no |
| low_vol (1997–2026; 2012) | -0.003 | -0.2 | +0.0 | -0.4 | +10.9% | +19.3% | +12.9% | no |
| rise3m_weak_peers (1997–2026; 2012) | -0.003 | -0.4 | -0.8 | +0.3 | +14.6% | +14.4% | +12.9% | no |
| smooth_mom (1997–2026; 2012) | -0.004 | -0.4 | -0.5 | -0.3 | +11.8% | +15.0% | +12.9% | no |
| book_to_market (2010–2026; 2018) | -0.009 | -0.8 | -1.1 | -0.3 | +15.7% | +16.9% | +14.5% | no |
| near_52w_high (1997–2026; 2012) | -0.010 | -0.9 | -0.7 | -0.7 | +11.0% | +16.0% | +12.9% | no |
| trend_200 (1997–2026; 2012) | -0.012 | -1.1 | -1.3 | -0.4 | +13.7% | +15.0% | +12.9% | no |
| mom_3 (1997–2026; 2012) | -0.019 | -2.0 | -1.6 | -1.2 | +14.8% | +14.8% | +13.0% | no |

## 2. £10,000 run by commit rules — no calendar, trade only on strong evidence

Money waits in an S&P 500 tracker. A stock is bought only when it has been in the top 5% on the score for 3 weekly checks in a row (up to 10 stocks), and sold only when it has fallen into the bottom half on 3 weekly checks in a row.

| Score | £ after HL costs | £ with no costs | S&P 500 £ | Yearly (costs) | S&P yearly | Worst fall | S&P worst | Trades / year | Typical hold | First half vs S&P | Second half vs S&P | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| trend_200 (1997–2026; 2012) | £250,521 | £559,336 | £157,080 | +11.4% | +9.7% | -66% | -55% | 16.8 | 235 days | -2.1%/yr | +6.1%/yr | no |
| rise_weak_sector_LABELS (1997–2026; 2012) | £207,292 | £657,460 | £157,080 | +10.7% | +9.7% | -75% | -55% | 23.2 | 246 days | -1.3%/yr | +3.7%/yr | no |
| low_accruals (2010–2026; 2018) | £151,760 | £191,733 | £87,877 | +17.5% | +13.8% | -37% | -29% | 3.9 | 731 days | +6.9%/yr | +0.7%/yr | no |
| roa (2010–2026; 2018) | £144,494 | £157,801 | £87,877 | +17.2% | +13.8% | -35% | -29% | 1.8 | 909 days | +1.2%/yr | +5.7%/yr | no |
| mom_3 (1997–2026; 2012) | £135,615 | £563,590 | £157,080 | +9.1% | +9.7% | -56% | -55% | 32.5 | 115 days | +1.4%/yr | -2.7%/yr | no |
| low_vol (1997–2026; 2012) | £134,916 | £176,466 | £157,080 | +9.1% | +9.7% | -36% | -55% | 1.4 | 2036 days | +3.8%/yr | -4.9%/yr | no |
| random (1997–2026; 2012) | £126,525 | £157,854 | £157,080 | +8.9% | +9.7% | -55% | -55% | 5.0 | 72 days | -0.4%/yr | -1.2%/yr | no |
| low_asset_growth (2010–2026; 2018) | £98,844 | £120,427 | £87,877 | +14.6% | +13.8% | -37% | -29% | 6.9 | 724 days | -0.3%/yr | +2.2%/yr | no |
| gross_profitability (2010–2026; 2018) | £79,817 | £81,616 | £87,877 | +13.1% | +13.8% | -29% | -29% | 0.7 | 775 days | +3.5%/yr | -4.6%/yr | no |
| mom_12_1_riskadj (1997–2026; 2012) | £79,261 | £126,920 | £157,080 | +7.2% | +9.7% | -63% | -55% | 14.8 | 326 days | -0.9%/yr | -4.1%/yr | no |
| quality_value (2010–2026; 2018) | £77,815 | £80,000 | £87,877 | +13.0% | +13.8% | -28% | -29% | 0.9 | 2181 days | +2.6%/yr | -4.2%/yr | no |
| quality_momentum (2010–2026; 2018) | £67,202 | £85,370 | £87,877 | +12.0% | +13.8% | -34% | -29% | 2.4 | 880 days | +1.6%/yr | -5.1%/yr | no |
| mom_12_1 (1997–2026; 2012) | £64,850 | £251,803 | £157,080 | +6.5% | +9.7% | -66% | -55% | 12.3 | 318 days | -3.2%/yr | -3.1%/yr | no |
| earnings_yield (2010–2026; 2018) | £52,407 | £54,271 | £87,877 | +10.3% | +13.8% | -50% | -29% | 5.2 | 558 days | -4.4%/yr | -2.5%/yr | no |
| fcf_yield (2010–2026; 2018) | £49,696 | £30,364 | £87,877 | +10.0% | +13.8% | -33% | -29% | 2.6 | 543 days | -5.0%/yr | -2.5%/yr | no |
| book_to_market (2010–2026; 2018) | £46,558 | £49,134 | £87,877 | +9.6% | +13.8% | -47% | -29% | 1.1 | 1405 days | -3.4%/yr | -4.9%/yr | no |
| rise_weak_peers (1997–2026; 2012) | £46,201 | £155,255 | £157,080 | +5.2% | +9.7% | -76% | -55% | 23.2 | 188 days | -1.2%/yr | -7.7%/yr | no |
| smooth_mom (1997–2026; 2012) | £39,423 | £86,311 | £157,080 | +4.7% | +9.7% | -64% | -55% | 14.3 | 300 days | -3.0%/yr | -6.9%/yr | no |
| near_52w_high (1997–2026; 2012) | £34,739 | £63,563 | £157,080 | +4.2% | +9.7% | -39% | -55% | 9.6 | 195 days | -1.9%/yr | -9.0%/yr | no |
| value_momentum (2010–2026; 2018) | £31,524 | £40,653 | £87,877 | +7.1% | +13.8% | -60% | -29% | 9.1 | 478 days | -8.3%/yr | -5.0%/yr | no |
| mom_6_1 (1997–2026; 2012) | £31,061 | £244,436 | £157,080 | +3.9% | +9.7% | -77% | -55% | 21.1 | 173 days | -9.3%/yr | -1.8%/yr | no |
| earnings_reaction (2004–2026; 2015) | £19,403 | £158,636 | £96,544 | +3.0% | +10.8% | -68% | -54% | 41.0 | 119 days | -8.9%/yr | -6.5%/yr | no |
| rise3m_weak_peers (1997–2026; 2012) | £1,581 | £55,997 | £157,080 | -6.0% | +9.7% | -90% | -55% | 33.5 | 123 days | -9.1%/yr | -22.4%/yr | no |
| reversal_1m (1997–2026; 2012) | £22 | £478,927 | £157,080 | -18.5% | +9.7% | -100% | -55% | 26.2 | 57 days | -34.8%/yr | -19.9%/yr | no |

## 2b. The same stock picks + the MARKET SWITCH

Identical rules, plus the one timing rule that held up on 1927–1999 data it had never seen: when the S&P 500 closes below its 200-day average 3 days running, everything moves to a bond fund; it goes back in after 3 closes above. **Beats buy-and-hold** means: +1%/yr or more in BOTH halves after HL costs, AND a smaller worst fall than the S&P 500. Compare every row with the first two: a score only adds value if it beats 'random picks + switch'.

| Score | £ after HL costs | S&P 500 £ | Yearly | S&P yearly | Worst fall | S&P worst | First half vs S&P | Second half vs S&P | Trades / yr | Beats buy-and-hold? | Picks add value vs random + switch? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| *S&P tracker + switch, no stocks* | £161,149 | £157,080 | +9.8% | +9.7% | -21% | -55% | +4.1%/yr | -4.6%/yr | 5.0 | — | — |
| rise_weak_sector_LABELS (1997–2026; 2012) | £820,557 | £157,080 | +15.9% | +9.7% | -40% | -55% | +10.6%/yr | +1.8%/yr | 35.3 | **YES** | yes, +6.8%/yr |
| mom_6_1 (1997–2026; 2012) | £384,975 | £157,080 | +13.0% | +9.7% | -34% | -55% | +6.7%/yr | -0.1%/yr | 43.7 | no | yes, +3.9%/yr |
| mom_12_1 (1997–2026; 2012) | £234,049 | £157,080 | +11.1% | +9.7% | -55% | -55% | +8.2%/yr | -5.3%/yr | 33.8 | no | yes, +2.1%/yr |
| trend_200 (1997–2026; 2012) | £173,090 | £157,080 | +10.0% | +9.7% | -52% | -55% | +2.8%/yr | -2.2%/yr | 38.6 | no | no, +0.9%/yr |
| random (1997–2026; 2012) | £133,923 | £157,080 | +9.1% | +9.7% | -22% | -55% | +3.9%/yr | -5.2%/yr | 8.6 | no | — |
| rise_weak_peers (1997–2026; 2012) | £124,109 | £157,080 | +8.8% | +9.7% | -52% | -55% | +6.4%/yr | -8.2%/yr | 43.3 | no | no, -0.3%/yr |
| mom_12_1_riskadj (1997–2026; 2012) | £101,613 | £157,080 | +8.1% | +9.7% | -50% | -55% | +5.7%/yr | -8.9%/yr | 34.9 | no | no, -1.0%/yr |
| mom_3 (1997–2026; 2012) | £76,039 | £157,080 | +7.0% | +9.7% | -45% | -55% | +3.6%/yr | -8.9%/yr | 51.3 | no | no, -2.1%/yr |
| near_52w_high (1997–2026; 2012) | £67,637 | £157,080 | +6.6% | +9.7% | -24% | -55% | +1.0%/yr | -7.2%/yr | 20.5 | no | no, -2.5%/yr |
| low_vol (1997–2026; 2012) | £49,790 | £157,080 | +5.5% | +9.7% | -38% | -55% | +1.1%/yr | -9.4%/yr | 29.2 | no | no, -3.6%/yr |
| smooth_mom (1997–2026; 2012) | £45,121 | £157,080 | +5.2% | +9.7% | -48% | -55% | +1.2%/yr | -10.3%/yr | 22.8 | no | no, -3.9%/yr |
| low_accruals (2010–2026; 2018) | £42,435 | £87,877 | +9.0% | +13.8% | -33% | -29% | -5.9%/yr | -3.9%/yr | 29.5 | no | no, -0.1%/yr |
| quality_value (2010–2026; 2018) | £24,785 | £87,877 | +5.5% | +13.8% | -34% | -29% | -6.7%/yr | -9.8%/yr | 26.3 | no | no, -3.5%/yr |
| book_to_market (2010–2026; 2018) | £21,772 | £87,877 | +4.7% | +13.8% | -50% | -29% | -11.8%/yr | -6.3%/yr | 28.2 | no | no, -4.3%/yr |
| low_asset_growth (2010–2026; 2018) | £21,639 | £87,877 | +4.7% | +13.8% | -43% | -29% | -10.7%/yr | -7.2%/yr | 32.4 | no | no, -4.4%/yr |
| quality_momentum (2010–2026; 2018) | £21,496 | £87,877 | +4.7% | +13.8% | -33% | -29% | -7.2%/yr | -11.1%/yr | 24.8 | no | no, -4.4%/yr |
| fcf_yield (2010–2026; 2018) | £20,318 | £87,877 | +4.3% | +13.8% | -49% | -29% | -14.0%/yr | -4.7%/yr | 29.6 | no | no, -4.8%/yr |
| roa (2010–2026; 2018) | £17,649 | £87,877 | +3.4% | +13.8% | -33% | -29% | -7.4%/yr | -13.2%/yr | 28.2 | no | no, -5.6%/yr |
| rise3m_weak_peers (1997–2026; 2012) | £17,255 | £157,080 | +1.8% | +9.7% | -47% | -55% | +0.7%/yr | -16.3%/yr | 49.4 | no | no, -7.2%/yr |
| gross_profitability (2010–2026; 2018) | £16,417 | £87,877 | +3.0% | +13.8% | -38% | -29% | -7.4%/yr | -14.1%/yr | 26.1 | no | no, -6.1%/yr |
| earnings_yield (2010–2026; 2018) | £10,740 | £87,877 | +0.4% | +13.8% | -50% | -29% | -12.7%/yr | -14.0%/yr | 32.8 | no | no, -8.7%/yr |
| earnings_reaction (2004–2026; 2015) | £7,107 | £96,544 | -1.5% | +10.8% | -57% | -54% | -11.2%/yr | -13.5%/yr | 53.2 | no | no, -10.6%/yr |
| value_momentum (2010–2026; 2018) | £4,554 | £87,877 | -4.6% | +13.8% | -58% | -29% | -17.3%/yr | -19.2%/yr | 32.4 | no | no, -13.6%/yr |
| reversal_1m (1997–2026; 2012) | £0 | £157,080 | -100.0% | +9.7% | -100% | -55% | -11.6%/yr | -114.4%/yr | 50.5 | no | no, -109.1%/yr |

## 3a. Sanity check of the 'no costs' column

Several scores that predict nothing show millions of pounds with no costs. That is not believable, so here is where each no-cost result came from. A one-day price move of more than 50% on a large company is usually bad data from Yahoo.

| Score | £ no costs | Best 3 trades | Share of profit from them | Holdings with a >50% one-day move |
|---|---|---|---|---|
| rise_weak_sector_LABELS | £657,460 | CEG +137% (2023-10), WELL +101% (2023-04), NRG +84% (2023-11) | 22% | 3: STT 2008-02-14, HBAN 2008-08-13, DXCM 2024-04-24 |
| mom_3 | £563,590 | WDC +507% (2025-08), NVDA +316% (2023-05), MRNA +88% (2026-09) | 57% | 10: UIS 1999-07-21, EP 2001-02-12, KMG 2002-04-01, EP 2003-04-25, KMG 2004-10-27, EP 2006-04-10 |
| trend_200 | £559,336 | MU +237% (2025-11), STX +237% (2025-08), WDC +158% (2025-11) | 42% | 8: EP 2000-11-14, KMG 2002-07-10, EP 2003-06-02, EP 2006-08-10, JNY 2008-09-11, EP 2009-03-26 |
| reversal_1m | £478,927 | SMCI +46% (2025-09), JWN +95% (2020-06), CHTR +30% (2026-10) | 11% | 41: MCIC 1997-12-09, EP 2000-05-11, CTXS 2000-04-19, GRA 2000-09-19, BVSN 2000-12-28, AMCC 2001-03-06 |
| mom_12_1 | £251,803 | GE +278% (2023-05), NVDA +213% (2023-12), WDC +91% (2025-12) | 30% | 10: UIS 1998-02-13, AAPL 1999-12-10, THC 2001-02-27, KMG 2002-10-31, CF 2008-09-11, THC 2008-10-02 |
| mom_6_1 | £244,436 | RCL +293% (2023-02), NVDA +209% (2023-08), WDC +83% (2025-11) | 34% | 9: EP 2000-12-20, KMG 2002-05-20, EP 2003-05-23, EP 2004-08-24, EP 2006-06-14, THC 2008-04-14 |
| low_accruals | £191,733 | AMZN +4018% (2010-03), DVN +178% (2021-04), LYV +133% (2023-02) | 46% | 3: NBR 2010-03-15, OXY 2015-03-17, PARA 2025-02-24 |
| low_vol | £176,466 | NEE +2177% (1997-02), RSG +214% (2019-08), DTE +1768% (1997-02) | 40% | 1: PARA 2023-10-24 |
| earnings_reaction | £158,636 | STX +127% (2026-02), TER +92% (2025-11), DELL +74% (2026-04) | 27% | 1: HBAN 2008-08-04 |
| random | £157,854 | MRO +33% (2021-02), NOV +31% (2020-10), APA +25% (2020-11) | 53% | 0 |
| roa | £157,801 | NVDA +2095% (2018-03), MA +2802% (2010-03), PM +690% (2010-03) | 78% | 0 |
| rise_weak_peers | £155,255 | HII +96% (2025-05), WELL +96% (2023-10), APA +75% (2025-09) | 23% | 8: PTC 1998-05-19, EP 2007-02-02, MBI 2008-02-29, EP 2009-02-26, FMCC 2008-03-31, TMUS 2011-06-01 |
| mom_12_1_riskadj | £126,920 | STX +111% (2025-12), NVDA +189% (2024-01), AXON +200% (2023-06) | 35% | 6: UIS 1998-03-09, AAPL 1999-12-03, TMUS 2011-04-11, NFLX 2011-02-18, NKTR 2018-04-17, CAM 2016-03-16 |
| low_asset_growth | £120,427 | HWM +764% (2021-03), GE +479% (2022-03), DD +271% (2020-03) | 75% | 2: DVN 2019-03-14, PARA 2023-09-08 |
| smooth_mom | £86,311 | GE +184% (2023-07), MSFT +209% (2018-02), NVDA +138% (2023-09) | 49% | 1: PARA 2022-12-29 |
| quality_momentum | £85,370 | NRG +221% (2022-06), SBUX +1087% (2010-03), FAST +1092% (2010-06) | 52% | 1: NFLX 2011-04-07 |
| gross_profitability | £81,616 | SHW +1721% (2010-03), UNH +1316% (2010-03), FAST +1163% (2010-07) | 65% | 1: NFLX 2011-01-04 |
| quality_value | £80,000 | GWW +1595% (2010-03), UNH +1316% (2010-03), WMT +848% (2010-04) | 59% | 0 |
| near_52w_high | £63,563 | MA +90% (2018-02), FRX +120% (2013-06), CSX +60% (2016-09) | 40% | 2: CSR 1998-08-20, PARA 2023-03-21 |
| rise3m_weak_peers | £55,997 | RCL +168% (2022-10), T +94% (2023-11), PM +73% (2024-06) | 34% | 8: EP 2007-01-26, JNS 2008-06-10, SOV 2008-08-20, JNY 2008-06-10, FHN 2008-09-25, EP 2009-03-26 |
| earnings_yield | £54,271 | PHM +516% (2014-03), UNM +219% (2021-03), AN +255% (2013-11) | 47% | 1: FMC 2025-02-24 |
| book_to_market | £49,134 | HIG +566% (2010-03), CNX +279% (2015-10), RF +432% (2010-03) | 47% | 2: PCG 2010-03-15, GNW 2010-03-15 |
| value_momentum | £40,653 | HCA +332% (2019-04), NRG +166% (2024-02), VRSN +142% (2016-03) | 48% | 0 |
| fcf_yield | £30,364 | ETR +317% (2013-03), VZ +336% (2010-03), FITB +279% (2010-03) | 64% | 2: GNW 2012-06-22, LUMN 2021-03-02 |

## 3. Where the money came from — was it a rule, or a few lucky stocks?

For every score whose commit portfolio ended ahead of the S&P 500 (after costs): its five best trades, and how much of all its trading profit came from just three stocks. If three trades are most of the profit, the 'rule' is really a few lucky holdings, and it would not repeat. A price jump of more than 100% in one day is flagged as a possible data error.

**trend_200** — trading profit £253,196; 43% of it from the best three trades. Possible data errors: EP 2000-11-14, KMG 2002-07-10, EP 2003-06-02, EP 2006-08-10, JNY 2008-09-18, EP 2009-03-26, EP 2010-02-02, DISCK 2021-03-04

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| STX | 2025-08-26 | 2026-11-11 | +237% | £41,393 |
| MU | 2025-11-19 | 2026-12-03 | +237% | £41,020 |
| WDC | 2025-11-19 | 2026-10-28 | +158% | £27,306 |
| NVDA | 2023-05-24 | 2025-03-19 | +285% | £25,147 |
| PLTR | 2024-11-19 | 2026-02-10 | +122% | £17,276 |

**rise_weak_sector_LABELS** — trading profit £225,066; 19% of it from the best three trades. Possible data errors: STT 2008-02-14, HBAN 2008-08-13, DXCM 2024-04-24

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| CEG | 2023-10-10 | 2024-10-22 | +137% | £18,484 |
| WELL | 2023-04-26 | 2025-04-16 | +101% | £12,855 |
| HAL | 2020-04-13 | 2021-04-01 | +182% | £12,392 |
| NRG | 2023-11-14 | 2024-10-22 | +84% | £12,011 |
| DVN | 2020-04-20 | 2021-04-01 | +173% | £11,865 |

**low_accruals** — trading profit £131,961; 50% of it from the best three trades. Possible data errors: MUR 2016-02-29, NBR 2010-03-15, OXY 2015-03-17, PARA 2025-02-24

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| AMZN | 2010-03-15 | still held | +4018% | £40,757 |
| LYV | 2023-02-09 | still held | +133% | £12,393 |
| FANG | 2021-06-17 | still held | +151% | £12,269 |
| CMG | 2017-03-10 | still held | +350% | £12,160 |
| MMM | 2024-03-01 | 2025-02-24 | +94% | £12,113 |

**roa** — trading profit £128,423; 81% of it from the best three trades. No suspect price jumps.

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| NVDA | 2018-03-15 | still held | +2095% | £69,140 |
| MA | 2010-03-15 | still held | +2802% | £28,425 |
| PM | 2010-03-15 | still held | +690% | £6,995 |
| WAT | 2010-05-18 | still held | +604% | £5,489 |
| VRSN | 2021-03-16 | still held | +87% | £4,195 |

**low_asset_growth** — trading profit £87,394; 73% of it from the best three trades. Possible data errors: DVN 2019-03-14, PARA 2023-09-08

| Stock | Bought | Sold | Return | £ gain |
|---|---|---|---|---|
| HWM | 2021-03-16 | 2026-03-02 | +764% | £33,296 |
| GE | 2022-03-04 | 2026-02-13 | +479% | £24,054 |
| DD | 2020-03-11 | still held | +271% | £6,592 |
| QCOM | 2019-03-07 | 2020-11-24 | +183% | £4,982 |
| COTY | 2020-03-18 | 2023-09-08 | +202% | £4,142 |


**Result:** No score cleared the bar. None told you reliably, in advance, which S&P 500 stocks would do best. WITH THE MARKET SWITCH, these beat buy-and-hold in both halves after costs with a smaller worst fall: rise_weak_sector_LABELS.

---
_Known bias: most bankrupt or taken-over companies have no Yahoo prices; those in the delisted archive are included. That flatters every score equally, so it does not change which score ranks best — but it flatters the £ figures._
