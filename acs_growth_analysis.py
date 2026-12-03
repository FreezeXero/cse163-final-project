"""Analyze ACS gross rent and minimum wage trends for CSE 163.

Run from the repository root after placing the combined ACS CSV in Datasets/.
Run with: python acs_growth_analysis.py
"""

import matplotlib.pyplot as plt
import pandas as pd

ACS_FILE = "Datasets/acs_median_gross_rent_seattle_nyc_2017_2025.csv"
WAGE_FILE = "Datasets/minimum_wage.csv"
YEARS = [2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025]


def calculate_acs_affordability(wages: pd.DataFrame,
                                acs: pd.DataFrame) -> pd.DataFrame:
    """Match ACS rents and minimum wages by city and year."""
    combined = acs.merge(wages, on=["city", "year"], validate="one_to_one")
    combined["monthly_income"] = (
        combined["minimum_wage_usd_per_hour"] * 40 * 52 / 12
    )
    combined["rent_share_pct"] = (
        combined["median_gross_rent"] / combined["monthly_income"] * 100
    )
    return combined.sort_values(["city", "year"]).reset_index(drop=True)


def calculate_growth(series: pd.Series) -> pd.Series:
    """Calculate percent change from the first year in a sorted series."""
    return (series / series.iloc[0] - 1) * 100


def save_growth_plot(rows: pd.DataFrame, city: str, filename: str) -> None:
    """Plot wage and ACS gross rent growth using a 2017 baseline."""
    wage_growth = calculate_growth(rows["minimum_wage_usd_per_hour"])
    rent_growth = calculate_growth(rows["median_gross_rent"])

    plt.figure(figsize=(9, 4.8))
    plt.plot(rows["year"], wage_growth, marker="o", linewidth=2,
             label="Minimum wage")
    plt.plot(rows["year"], rent_growth, marker="o", linewidth=2,
             label="ACS median gross rent")
    plt.xlabel("Year")
    plt.ylabel("Change from 2017 (%)")
    plt.title(city + ": Minimum Wage vs. ACS Rent Growth")
    plt.xticks(YEARS)
    plt.grid(alpha=0.2)
    plt.legend()
    plt.tight_layout()
    plt.savefig(filename, dpi=220)
    plt.close()
    print(city + " minimum wage growth: " +
          str(round(wage_growth.iloc[-1], 1)) + "%")
    print(city + " ACS gross rent growth: " +
          str(round(rent_growth.iloc[-1], 1)) + "%")


def save_affordability_plot(data: pd.DataFrame) -> None:
    """Plot rent relative to hypothetical gross minimum-wage earnings."""
    plt.figure(figsize=(9, 4.8))
    for city in ["Seattle", "New York City"]:
        rows = data[data["city"] == city].sort_values("year")
        plt.plot(rows["year"], rows["rent_share_pct"], marker="o",
                 linewidth=2, label=city)
    plt.xlabel("Year")
    plt.ylabel("ACS median gross rent / gross monthly wage (%)")
    plt.title("ACS Rent Share of Full-Time Minimum-Wage Income")
    plt.xticks(YEARS)
    plt.grid(alpha=0.2)
    plt.legend()
    plt.tight_layout()
    plt.savefig("acs_affordability.png", dpi=220)
    plt.close()


def main() -> None:
    """Read the ACS and wages, then save a table and three plots."""
    acs = pd.read_csv(ACS_FILE)
    wages = pd.read_csv(WAGE_FILE)
    wages = wages[["city", "year", "minimum_wage_usd_per_hour"]]
    data = calculate_acs_affordability(wages, acs)

    assert len(data) == 16, "Expected 8 years for each city"
    for city, filename in [("Seattle", "acs_seattle_growth.png"),
                           ("New York City", "acs_nyc_growth.png")]:
        rows = data[data["city"] == city].sort_values("year")
        assert rows["year"].tolist() == YEARS, "Missing or extra years"
        save_growth_plot(rows, city, filename)

    data.to_csv("acs_affordability_by_year.csv", index=False)
    save_affordability_plot(data)
    print("Saved ACS affordability data and three figures.")


if __name__ == "__main__":
    main()
