"""Join Amazon valuation downside to a Meridian position-size screen."""

from io import StringIO
from pathlib import Path

import pandas as pd

from portfolio import (covariance_matrix, estimate_from_prices, expected_return,
                       portfolio_volatility, search_lowest_risk)
from valuation import VALUATION_DATE, run_analysis

DATA = Path(__file__).parent / "Data"
TARGET = 0.065
RESERVE = 0.03


def portfolio_baseline():
    prices = pd.read_csv(DATA / "prices.csv", parse_dates=["Date"])
    eligible = prices.loc[prices["Date"] <= pd.Timestamp(VALUATION_DATE)]
    sleeves, correlations, months = estimate_from_prices(
        StringIO(eligible.to_csv(index=False))
    )
    portfolio = search_lowest_risk(
        sleeves, correlations, TARGET, RESERVE, ("SGOV",)
    )
    return portfolio, eligible["Date"].max().date(), months


def funding_statistics(scenarios, baseline_weights):
    """Evaluate funded trades using a common monthly price window."""
    etf = pd.read_csv(DATA / "prices.csv", parse_dates=["Date"])
    etf = etf.loc[etf["Date"] <= pd.Timestamp(VALUATION_DATE)]
    amzn = pd.read_csv(DATA / "amzn_monthly.csv", parse_dates=["Date"])
    prices = etf.merge(amzn, how="left", on="Date", validate="one_to_one")
    if prices["AMZN"].isna().any():
        raise ValueError("AMZN price history does not cover the ETF observation window.")
    sleeves, correlations, months = estimate_from_prices(StringIO(prices.to_csv(index=False)))
    covariance = covariance_matrix(sleeves, correlations)
    results = {}
    for name, sgov, vt, direct_amzn in scenarios:
        weights = baseline_weights | {"SGOV": sgov, "VT": vt, "AMZN": direct_amzn}
        results[name] = (
            expected_return(weights, sleeves),
            portfolio_volatility(weights, covariance, sleeves),
        )
    return results, months


def screen_position(case_value, downside_value, price, requested_weight,
                    loss_budget, margin_of_safety):
    """Measure incremental direct-position loss if price falls to downside DCF."""
    if price <= 0 or not 0 <= requested_weight <= 1:
        raise ValueError("Price and position size are invalid.")
    downside_fraction = max(0, 1 - downside_value / price)
    loss = requested_weight * downside_fraction
    entry_price = case_value * (1 - margin_of_safety)
    return {
        "stressed_loss": loss,
        "max_direct_weight": min(1.0, loss_budget / downside_fraction) if downside_fraction > 0 else 1.0,
        "entry_price": entry_price,
        "valuation_pass": price <= entry_price,
        "loss_budget_pass": loss <= loss_budget + 1e-12,
    }


def baseline_decision(scenario_price=None):
    case = run_analysis({})
    price = case["reference_price"] if scenario_price is None else scenario_price
    downside = run_analysis({
        "operating_margin_change": -0.01,
        "capex_rate_change": 0.02,
    })
    base_portfolio, last_date, months = portfolio_baseline()
    requested_weight = 0.01
    screen = screen_position(
        case["value_per_share"], downside["value_per_share"],
        price, requested_weight, 0.005, 0.20,
    )
    if base_portfolio is None:
        action = "Defer and review the portfolio mandate"
    elif screen["valuation_pass"] and screen["loss_budget_pass"]:
        action = "Advance the proposed sleeve to portfolio review"
    else:
        action = "Defer the direct AMZN position"
    return {
        "action": action,
        "system_status": "Revise before decision use",
        "valuation_date": VALUATION_DATE.isoformat(),
        "last_portfolio_observation": last_date.isoformat(),
        "portfolio_return_observations": months,
        "portfolio": base_portfolio,
        "reference_price": case["reference_price"],
        "case_value": case["value_per_share"],
        "downside_value": downside["value_per_share"],
        "requested_direct_weight": requested_weight,
        **screen,
    }
