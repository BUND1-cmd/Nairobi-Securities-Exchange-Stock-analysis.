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