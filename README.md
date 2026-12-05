# CSE 163 Final Project

UW CSE 163 Autumn 2026 Final Project — Group Data Analysis.

## Project files

- `data_cleaning.py` contains rental data preparation code.
- `wage_affordability.py` contains the wage and rent affordability analysis.
- `eda_statistics_and_growth.py` contains additional separate analyses of wage and rent.
- `test_wage_affordability.py` contains checks for the affordability calculation.
- `Datasets/` contains the supplied rental and minimum-wage data files.

## Reproduce

Prepare the files with pandas, matplotlib, plotly installed:
- Run `data_cleaning.py` to generate the cleaned data files.
- Run `wage_affordability.py` to plot minimum wage and rental price affordability analysis.
- Run `eda_statistics_and_growth.py` for supplementary wage vs rent plots.

The cities use different rental-price measures, so the results are not directly comparable.

# ACS rent update

This package adds comparable ACS 1-year median gross rent estimates for **Seattle city, WA** and **New York city, NY**, from **2017–2019 and 2021–2025** (there is no standard ACS 1-year estimate for 2020).

## Upload to GitHub

Copy into the root of `FreezeXero/cse163-final-project`:

- `Datasets/acs_median_gross_rent_seattle_nyc_2017_2025.csv` (new dataset)
- `acs_growth_analysis.py` (new script)
- `test_acs_growth_analysis.py` (new tests)
- `acs_affordability_by_year.csv` (derived data for report/presentation)
- `acs_seattle_growth.png`, `acs_nyc_growth.png`, `acs_affordability.png` (full-resolution charts)

Keep existing `Datasets/minimum_wage.csv`, `data_cleaning.py`, and existing charts. This is an **additional ACS-based analysis**, not a replacement for the city-specific within-city trend analysis.

## Reproduce

From the repository root, with pandas and matplotlib installed:

```
python acs_growth_analysis.py
python test_acs_growth_analysis.py
```

The script reads the team's existing `Datasets/minimum_wage.csv` and the new ACS CSV; it regenerates the derived CSV and 3 plots.

## Source and interpretation

ACS 1-Year Detailed Table B25064 (`B25064_001E`), *Median Gross Rent (Dollars)*, for the two city geographies (GEOIDs `1600000US5363000` and `1600000US3651000`). Official Census source: https://data.census.gov/table/ACSDT1Y2025.B25064

The input values were checked against the two original Census download ZIPs, year by year. The 2020 values are not invented or interpolated.

The affordability ratio is ACS median gross rent divided by hypothetical gross monthly income for a worker earning the minimum wage at 40 hours/week, 52 weeks/year. This is **not** the observed rent burden of typical renters, and should not be generalized to all minimum-wage workers. ACS gross rent covers occupied rental units and certain utilities, not newly advertised apartments.

2017–2025 endpoint changes: Seattle wages +38.4%, ACS gross rent +36.3%; NYC wages +50.0%, ACS gross rent +36.4%.
