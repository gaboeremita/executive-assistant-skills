"""How the year would end, from the closed months and three views of the rest."""

import pandas as pd

from .comparison import percent_of, verdict
from .errors import DataProblem
from .ledger import Ledger


def full_year(ledger, accounts, profit, year):
    """One row for each line and scenario of the remaining months:

    Company forecast: the company's own, when it has one.
    Rest on budget: the remaining months go as planned.
    Gap continues: each remaining month misses or beats its budget by the average of the closed ones.
    """
    closed, rest = _split(ledger, year)
    has_forecast = _has_every_month(ledger, "forecast", rest)
    rows = []
    for account in accounts:
        if ledger.tree.kind(account) == "level":
            raise DataProblem(f"{ledger.tree.name(account)} is a level, which has no total for the year. Leave it out of the outlook.")
        budget = ledger.within(year).total(account, "budget")
        so_far = ledger.within(closed).total(account, "actual")
        gap = so_far - ledger.within(closed).total(account, "budget")
        rest_of_budget = ledger.within(rest).total(account, "budget")
        ends = {
            **({"Company forecast": ledger.within(rest).total(account, "forecast")} if has_forecast else {}),
            "Rest on budget": rest_of_budget,
            "Gap continues": rest_of_budget + gap / len(closed) * len(rest),
        }
        effect = ledger.tree.effect_on(account, profit)
        for scenario, remaining in ends.items():
            difference = so_far + remaining - budget
            rows.append({
                "line": ledger.tree.name(account),
                "scenario": scenario,
                "closed_months": round(so_far, 2),
                "remaining_months": round(remaining, 2),
                "full_year": round(so_far + remaining, 2),
                "budget": round(budget, 2),
                "difference": round(difference, 2),
                "percent": percent_of(difference, budget),
                "verdict": verdict(difference * effect, budget) if effect else "neither",
            })
    return pd.DataFrame(rows)


def rate_sensitivity(ledger, accounts, profit, year, percent):
    """The outlook if the currencies whose future rate is unknown lose or gain value against the reporting one."""
    held = ledger.rows["rate_is_held"] & ledger.rows["month"].isin(year)
    if not held.any():
        raise DataProblem("Every exchange rate of the year is known, so there is nothing to vary.")
    tables = []
    for label, change in ((f"Currencies {percent}% weaker", 1 + percent / 100), ("Last known rates", 1), (f"Currencies {percent}% stronger", 1 - percent / 100)):
        rows = ledger.rows.copy()
        rows.loc[held, "value"] = rows.loc[held, "value"] / change
        table = full_year(Ledger.of(rows, ledger.tree), accounts, profit, year)
        tables.append(table.assign(exchange_rates=label)[["line", "scenario", "exchange_rates", "full_year", "budget", "difference", "verdict"]])
    return pd.concat(tables, ignore_index=True)


def closed_months(ledger, year):
    return _split(ledger, year)[0]


def _split(ledger, year):
    if not _has_every_month(ledger, "budget", year):
        raise DataProblem(f"The budget lacks some months between {year[0]} and {year[-1]}.")
    actual = set(ledger.rows.loc[ledger.rows["scenario"] == "actual", "month"])
    closed = [month for month in year if month in actual]
    if not closed:
        raise DataProblem(f"No month between {year[0]} and {year[-1]} has results yet.")
    if closed != list(year[: len(closed)]):
        raise DataProblem("The closed months have a gap. Find the results of the missing ones first.")
    rest = list(year[len(closed):])
    if not rest:
        raise DataProblem(f"Every month until {year[-1]} is closed, so the year needs no outlook.")
    return closed, rest


def _has_every_month(ledger, scenario, months):
    return set(months) <= set(ledger.rows.loc[ledger.rows["scenario"] == scenario, "month"])
