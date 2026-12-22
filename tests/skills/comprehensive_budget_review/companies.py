"""Two made-up companies that keep their books in different ways.

`trailmaker` closes its year in June, reports in US dollars and numbers its
accounts. `nordlys` closes in December, reports in pounds, uses codes that
start with zero, and calls everything by other names.
"""

import pandas as pd


def table(columns, *rows):
    return pd.DataFrame(list(rows), columns=columns.split())


def months(first, count):
    return [str(month) for month in pd.period_range(first, periods=count, freq="M")]


def trailmaker(**changes):
    accounts = table(
        "account parent name operator kind",
        (1, None, "Net Income", "+", "money"),
        (2, 1, "Operating Profit", "+", "money"),
        (3, 2, "Net Sales", "+", "money"),
        (4, 3, "Gross Sales", "+", "money"),
        (5, 3, "Returns", "-", "money"),
        (6, 2, "Cost of Goods", "-", "money"),
        (7, 2, "Operating Expenses", "-", "money"),
        (8, 7, "Salaries", "+", "money"),
        (9, 7, "Rent", "+", "money"),
        (10, None, "Statistics", "~", "quantity"),
        (11, 10, "Bikes", "~", "quantity"),
        (12, 10, "Employees", "~", "level"),
    )
    budget = {4: 1000, 5: 50, 6: 600, 8: 200, 9: 100, 11: 10, 12: 4}
    actual = {"West": {4: 880, 5: 50, 6: 520, 8: 150, 9: 100, 11: 8, 12: 3}, "Berlin": {4: 1050, 5: 40, 6: 630, 8: 210, 9: 100, 11: 10, 12: 4}}
    currencies = {"West": "USD", "Berlin": "EUR"}
    rows = [
        (month, unit, account, scenario, currencies[unit], amount)
        for month in months("2025-07", 12)
        for unit in currencies
        for scenario, amounts in (("Actual", actual[unit]), ("Budget", budget))
        for account, amount in amounts.items()
    ]
    given = {
        "figures": table("month unit account scenario currency amount", *rows),
        "accounts": accounts,
        "rates": table("month currency currency_per_reporting", *((month, "EUR", 0.5) for month in months("2025-07", 12))),
        "period": ("2025-07", "2026-06"),
        "profit": "Net Income",
        "reporting_currency": "USD",
    }
    return {**given, **changes}


def nordlys(**changes):
    accounts = table(
        "account parent name operator kind",
        ("0100", None, "Result", "+", "money"),
        ("0110", "0100", "Turnover", "+", "money"),
        ("0120", "0100", "Materials", "-", "money"),
        ("0130", "0100", "Overheads", "-", "money"),
        ("0131", "0130", "Staff", "+", "money"),
        ("0132", "0130", "Research", "+", "money"),
    )
    plan = {"0110": 100, "0120": 60, "0131": 70, "0132": 20}
    # A loss-making start-up: January's staff cost was paid early, and a grant refunded research in March.
    happened = {
        "2026-01": {"0110": 90, "0120": 55, "0131": 100, "0132": 20},
        "2026-02": {"0110": 95, "0120": 58, "0131": 40, "0132": 20},
        "2026-03": {"0110": 98, "0120": 60, "0131": 70, "0132": -40},
        "2026-04": {"0110": 96, "0120": 60, "0131": 70, "0132": 20},
    }
    rows = [(month, "Oslo", account, "budget", "NOK", amount) for month in months("2026-01", 12) for account, amount in plan.items()]
    rows += [(month, "Oslo", account, "actual", "NOK", amount) for month, amounts in happened.items() for account, amount in amounts.items()]
    given = {
        "figures": table("month unit account scenario currency amount", *rows),
        "accounts": accounts,
        "rates": table("month currency reporting_per_currency", *((month, "NOK", 0.1) for month in months("2026-01", 6))),
        "period": ("2026-01", "2026-04"),
        "profit": "Result",
        "reporting_currency": "GBP",
    }
    return {**given, **changes}
