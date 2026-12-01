# NSE Bank Share Price Volatility and Banking-Sector NPL, 2020 to 2024

**Question:** Do listed Kenyan bank share prices become more volatile in years when sector non-performing loans (NPL) rise?

**Author:** Peter Bundi

## Summary

Across 10 NSE-listed banks, average 20-day volatility of daily returns is higher in years when sector NPL rose (0.0187) than in years when it fell (0.0163), a gap of 0.0024. Nine of 10 banks show the pattern. Excluding 2020 halves the gap, so the result is weaker than the full sample suggests.

## Data

| Source | Content | Access |
|---|---|---|
| Mendeley Data (Barack Wanjawa), NSE All Stocks Prices, versions listed in `DATA_DICTIONARY.md` | Daily prices and volume for all NSE securities, 2 January 2020 to 31 December 2024 | Free download, CC BY 4.0. Prices originate from the NSE; check the terms before reuse. |
| World Bank, `FB.AST.NPER.ZS`, Kenya | Bank non-performing loans to total gross loans, annual, sector level | `https://data.worldbank.org/indicator/FB.AST.NPER.ZS?locations=KE` |

The raw CSV files are not stored in this repository. Place them in `data/raw/` using the names in `DATA_DICTIONARY.md`. Each file's source, version and download date is recorded there.

## How to run

```bash
pip install -r requirements.txt
python src/clean.py       # combines the five years and writes data/clean/banks_2020_2024.csv
python src/returns.py     # daily returns, volatility, NPL labels, primary table and robustness output
python src/visuals.py     # saves charts/stage6_volatility_dashboard.png
```

Run the commands from the project folder.

## Dashboard

![Volatility dashboard](charts/stage6_volatility_dashboard.png)

Four panels: the bank-average volatility gap, the gap by bank, the robustness tests, and the IMH volatility series with and without the August 2024 spike.

## Findings

1. **Volatility is higher in years when sector NPL rose.** Average 20-day volatility was 0.0187 in rising-NPL years, against 0.0163 in falling-NPL years, a gap of 0.0024 (about 15%).
2. **The pattern is widespread but not universal.** Nine of the 10 banks show higher volatility in rising-NPL years. The exception is SBIC.
3. **The result weakens, but holds, without 2020.** Excluding the COVID year halves the gap to 0.0012. The return difference between rising and falling years is not robust, so returns are not reported as a finding.

## Limitations

- Five years of data give two falling years (2021, 2022) and three rising years (2020, 2023, 2024). The conclusions rest on very few independent periods.
- The NPL series is sector-level and annual. It cannot show whether the banks with the highest NPL ratios fell the most.
- The market reference is an equal-weighted average of 10 banks, not the NSE banking index.
- Prices are unadjusted for dividends, so price returns understate shareholder returns in dividend years.
- IMH's volatility depends on an unexplained trade in August 2024. The spike is excluded from the primary result, and IMH's individual result is weak.
- The analysis finds an association between NPL and volatility, not a cause.

## Recommendation

For a portfolio manager holding NSE bank stocks: treat rising sector NPL as a signal to expect higher price volatility, and size bank positions with that in mind. The return effect is not reliable, so this is a risk-management input, not a trading signal. Before acting on it, test it with bank-level NPL ratios from CBK bank supervision reports.

## Method

- **Return:** day price divided by the last traded price, minus 1. No-trade days produce no return.
- **Universe:** ABSA, COOP, DTK, EQTY, HFCK, IMH, KCB, NCBA, SBIC and SCBK. NBK is excluded because it had no trades in practice across 2020 to 2024.
- **Corporate action:** IMH's 1:1 bonus issue (book closure 10 May 2021). Prices before 11 May 2021 are halved and volume doubled.
- **Spike flag:** IMH rows from 21 to 30 August 2024 are flagged and excluded from the primary result. The spike rows are included in robustness test 3.
- **Market reference:** equal-weighted average of the 10 banks' daily returns.
- **Volatility:** standard deviation of daily returns over a rolling 20-trading-day window, restarted for each bank.
- **NPL label:** a year is "rising" if its NPL is higher than the previous year's, otherwise "falling". 2019 is the base year.
- **Primary test:** average volatility and return in rising versus falling years, per bank and for the bank average.
- **Robustness:** excluding 2020; 10-day and 40-day windows; including the spike rows.

## Project structure

```
src/clean.py        load, standardise, adjust and flag the raw files
src/returns.py      returns, volatility, labels, primary table and robustness output
src/visuals.py      dashboard
data/raw/           original CSVs (not in repo)
data/clean/         cleaned bank file (not in repo)
charts/             saved dashboard
ANALYSIS_LOG.md     analysis decisions and robustness results
CLEANING_LOG.md     cleaning decisions and row counts
DATA_DICTIONARY.md  sources, versions, licences and column definitions
```