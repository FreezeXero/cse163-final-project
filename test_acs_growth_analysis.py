"""Basic tests for the ACS data join and growth calculations."""

import pandas as pd
from acs_growth_analysis import calculate_acs_affordability, calculate_growth


def test_join_and_affordability() -> None:
    """Check city/year join and monthly pay and affordability math."""
    wages = pd.DataFrame({"city": ["Seattle", "New York City"],
                          "year": [2025, 2025],
                          "minimum_wage_usd_per_hour": [20.0, 15.0]})
    rents = pd.DataFrame({"city": ["Seattle", "New York City"],
                          "year": [2025, 2025],
                          "median_gross_rent": [2000, 1500]})
    result = calculate_acs_affordability(wages, rents)
    assert len(result) == 2
    seattle = result[result["city"] == "Seattle"].iloc[0]
    assert seattle["monthly_income"] == 20 * 40 * 52 / 12
    assert abs(seattle["rent_share_pct"] -
               2000 / (20 * 40 * 52 / 12) * 100) < 0.001
    nyc = result[result["city"] == "New York City"].iloc[0]
    assert nyc["median_gross_rent"] == 1500


def test_growth() -> None:
    """Check 2017-based percent change calculations."""
    values = pd.Series([100, 125, 150])
    assert calculate_growth(values).tolist() == [0, 25, 50]


def main() -> None:
    test_join_and_affordability()
    test_growth()
    print("ACS analysis tests passed!")


if __name__ == "__main__":
    main()
