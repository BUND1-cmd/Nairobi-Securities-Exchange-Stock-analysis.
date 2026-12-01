Analysis log

Decisions made before running the analysis. Changes after this point must be recorded here with a reason and a date.

Question

Primary: did listed Kenyan bank share prices fall in years when sector NPL rose, and did the highest-NPL banks fall the most?

Decisions

1. **Return definition.** Daily price return: day_price today divided by the last traded price before it, minus 1. No-trade days produce no return, so illiquid days do not create false zeros. Dividends are excluded from the primary result and tested in Stage 5.
2. **Universe.** 10 banks: ABSA, COOP, DTK, EQTY, HFCK, IMH, KCB, NCBA, SBIC, SCBK. NBK is excluded because it had no trades in practice across 2020 to 2024.
3. **Market reference.** Equal-weighted average of the 10 banks' daily returns. The data has no market-capitalisation weights, so equal weighting is the simplest transparent option. Stated as a limitation.
4. **Volatility.** Standard deviation of daily returns over a rolling 20-trading-day window.
5. **NPL year label.** A year is "rising" if its NPL is higher than the previous year's, otherwise "falling". 2019 is the base year for 2020. Every trading day in a year takes that year's label. The first year, 2020, uses 2019 from the Kenya dataset.
6. **Primary test.** Average daily return and volatility in rising years versus falling years, per bank and for the bank average. Event-study windows around NPL changes are a Stage 5 robustness check, not the primary result.
7. **Bonus adjustment.** Already applied in the clean file (IMH, 11 May 2021). The 21 to 30 August 2024 IMH spike rows are flagged and excluded from the primary result, and tested in Stage 5 with and without them.

## Known limitations (to carry into the findings)

- Five years of annual NPL data gives only five rising-or-falling labels per year. Small sample.
- Equal weighting over 10 banks may not match the NSE banking index.
- Price returns understate shareholder returns in years with dividends.
- Annual NPL cannot show the timing of changes within a year.

stage 4 results
NPL labels: {2020: 'rising', 2021: 'falling', 2022: 'falling', 2023: 'rising', 2024: 'rising'}
           date       ret    vol_20 npl_label
3679 2021-05-03  0.020431  0.020598   falling
3690 2021-05-04 -0.042269  0.021424   falling
3701 2021-05-05 -0.006969  0.021418   falling
3712 2021-05-06 -0.002339  0.020481   falling
3723 2021-05-07 -0.001172  0.020420   falling
3734 2021-05-10  0.000000  0.020443   falling
3745 2021-05-11  0.166667  0.043484   falling
3756 2021-05-12 -0.012072  0.043592   falling
                avg_ret  avg_vol  days
code npl_label                        
ABSA falling     0.0006   0.0126   496
     rising      0.0002   0.0132   741
COOP falling     0.0001   0.0122   496
     rising      0.0001   0.0134   743
DTK  falling    -0.0007   0.0172   482
     rising      0.0001   0.0191   724
EQTY falling     0.0005   0.0139   496
     rising     -0.0003   0.0159   743
HFCK falling     0.0004   0.0295   494
     rising      0.0001   0.0327   737
IMH  falling    -0.0004   0.0148   491
     rising      0.0010   0.0185   701
KCB  falling     0.0001   0.0120   496
     rising     -0.0001   0.0181   743
NCBA falling     0.0010   0.0176   495
     rising      0.0000   0.0187   743
SBIC falling     0.0009   0.0272   381
     rising      0.0005   0.0243   666
SCBK falling     0.0000   0.0088   495
     rising      0.0006   0.0141   741
           avg_ret  avg_vol  days
npl_label                        
falling     0.0002   0.0163  4822
rising      0.0002   0.0187  7282

stage 5 robustness
Test 1: excluding 2020

- Volatility gap (rising minus falling, bank average): 0.0024 full sample, 0.0012 excluding 2020. Halved; direction holds.
- Banks with higher volatility in rising years: 9 of 10 full sample, 7 of 10 excluding 2020.
- Average daily return: rising 0.0002 full sample, 0.0009 excluding 2020. The return difference depends on 2020 and is not reported as a finding.
- Conclusion: the volatility pattern is weaker than the full sample suggests, but it doesn't depend entirely on 2020. Report as weak, with two rising and two falling years remaining.
TEST 2
--- Test 2: 10-day window ---
           avg_ret  avg_vol  days
npl_label                        
falling     0.0002   0.0156  4822
rising      0.0002   0.0178  7282
--- Test 2: 40-day window ---
           avg_ret  avg_vol  days
npl_label                        
falling     0.0002   0.0168  4822
rising      0.0002   0.0194  7282
Test 3: spike rows included

- Bank average gap: 0.0024 excluded, 0.0028 included. Including the spike widens the gap.
- IMH gap: 0.0037 excluded, 0.0081 included. The spike more than doubles IMH's gap, so IMH's individual result depends on an unexplained trade.
- Other nine banks change by less than 0.001. Their results are unaffected.
- Decision: spike rows stay excluded from the primary result, as decided before the analysis.

Stage 5 summary

- Test 1 (excluding 2020): gap halves to 0.0012. Direction holds, but weaker.
- Test 2 (window length): gap stable at 0.0022 to 0.0026 across 10, 20 and 40 days.
- Test 3 (spike rows): primary exclusion is the conservative choice. IMH is sensitive.
- Overall: rising-NPL years show higher volatility, with a gap of about 0.001 to 0.003 (about 6% to 17% of the falling-year level). The return difference is not robust, because it depends on 2020. Report the volatility pattern as a weak, consistent finding.