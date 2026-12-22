"""Actual results next to the budget, and whether each difference helps profit."""

import pandas as pd

from .checks import require_sum
from .errors import DataProblem


def verdict(impact, scale=0.0):
    if abs(impact) <= tolerance(scale):
        return "on budget"
    return "favorable" if impact > 0 else "unfavorable"


def tolerance(scale):
    """What rounding alone can leave between two ways of adding the same amounts."""
    return 0.01 + abs(scale) * 1e-9


def percent_of(difference, base):
    """The difference as a share of the size of the base, so a smaller loss reads as an improvement."""
    return None if abs(base) <= tolerance(0) else round(difference / abs(base) * 100, 1)


def compare(ledger, accounts, profit, by=(), base="budget", ledger_of_base=None):
    """One row for each account, and group, with its actual amount, its budget and the difference."""
    by = list(by)
    base_ledger = ledger_of_base or ledger
    rows = []
    for account in accounts:
        actual, planned = _aligned(ledger.total(account, "actual", by), base_ledger.total(account, "actual" if base == "last_year" else base, by))
        if by and ledger.tree.kind(account) != "level":
            require_sum(f"{ledger.tree.name(account)} by {', '.join(by)}", actual.sum(), ledger.total(account, "actual"))
        effect = ledger.tree.effect_on(account, profit)
        for group in actual.index:
            difference = actual[group] - planned[group]
            rows.append({
                "line": ledger.tree.name(account),
                **dict(zip(by, group if isinstance(group, tuple) else (group,))),
                "actual": round(actual[group], 2),
                base: round(planned[group], 2),
                "difference": round(difference, 2),
                "percent": percent_of(difference, planned[group]),
                "profit_impact": round(difference * effect, 2) if effect else None,
                "verdict": verdict(difference * effect, planned[group]) if effect else "neither",
            })
    return pd.DataFrame(rows)


def beyond_threshold(ledger, profit, percent, amount, by):
    """Each month and account whose difference passes both limits of the company, largest first.

    An account without a budget passes the percentage, since any amount is more than was planned.
    """
    posted = [account for account in ledger.rows["account"].unique() if ledger.tree.effect_on(account, profit)]
    if not posted:
        raise DataProblem(f"No figures belong to {ledger.tree.name(profit)}.")
    table = compare(ledger, posted, profit, by=["month", *by])
    passes = (table["difference"].abs() > amount) & (table["difference"].abs() > table["budget"].abs() * percent / 100)
    flagged = table[passes].sort_values("profit_impact", key=lambda impact: impact.abs(), ascending=False)
    return flagged.assign(month=flagged["month"].astype(str)).reset_index(drop=True), len(table)


def offsets(table, group):
    """How much of each line's difference helped and how much hurt, before they cancel out."""
    return table.groupby("line", sort=False)["profit_impact"].agg(
        favorable=lambda impact: round(impact[impact > 0].sum(), 2),
        unfavorable=lambda impact: round(impact[impact < 0].sum(), 2),
        net=lambda impact: round(impact.sum(), 2),
        **{f"{group}s_favorable": lambda impact: int((impact > 0).sum()), f"{group}s_unfavorable": lambda impact: int((impact < 0).sum())},
    ).reset_index()


def _aligned(actual, planned):
    """Both as series over the same groups, with zero where one has none."""
    if not isinstance(actual, pd.Series):
        return pd.Series([actual]), pd.Series([planned])
    groups = actual.index.union(planned.index)
    return actual.reindex(groups, fill_value=0.0), planned.reindex(groups, fill_value=0.0)
