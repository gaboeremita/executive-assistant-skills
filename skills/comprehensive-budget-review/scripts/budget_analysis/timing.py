"""Whether a difference happened once, keeps happening or was made up later."""

import pandas as pd

from .comparison import compare

# A difference that has mostly gone by the end of the period came back.
LEFT_AFTER_REVERSAL = 0.25
# The share of the whole difference that makes a single month the reason for it.
SHARE_OF_ONE_MONTH = 0.6
# The share of the months on the same side that makes a difference lasting.
MONTHS_ON_ONE_SIDE = 0.75
FEWEST_MONTHS = 3


def by_month(ledger, account, profit):
    """The line month by month, with its running difference."""
    table = compare(ledger, [account], profit, by=["month"]).sort_values("month")
    table["running_difference"] = table["difference"].cumsum().round(2)
    return table.assign(month=table["month"].astype(str)).reset_index(drop=True)


def patterns(ledger, accounts, profit, by=()):
    """For each line, and group, how its difference spread over the months.

    lasting: most months fall on the side of the total.
    one month: a single month explains most of it.
    reversed: it built up and later months made up for it.
    mixed: none of these.
    """
    by = list(by)
    table = compare(ledger, accounts, profit, by=[*by, "month"]).sort_values("month")
    rows = []
    for group, months in table.groupby(["line", *by], sort=False):
        differences = months["difference"]
        total = differences.sum()
        largest = months.loc[differences.abs().idxmax()]
        rows.append({
            **dict(zip(["line", *by], group)),
            "difference": round(total, 2),
            "months_favorable": int((months["verdict"] == "favorable").sum()),
            "months_unfavorable": int((months["verdict"] == "unfavorable").sum()),
            "largest_month": str(largest["month"]),
            "largest_month_difference": largest["difference"],
            "pattern": _pattern(differences.reset_index(drop=True)),
        })
    return pd.DataFrame(rows)


def _pattern(differences):
    total = differences.sum()
    if len(differences) < FEWEST_MONTHS:
        return "too few months"
    furthest = differences.cumsum().abs().max()
    if furthest <= 0.01:
        return "none"
    if abs(total) <= furthest * LEFT_AFTER_REVERSAL:
        return "reversed"
    same_side = differences[differences * total > 0]
    if same_side.abs().max() >= abs(total) * SHARE_OF_ONE_MONTH:
        return "one month"
    return "lasting" if len(same_side) >= len(differences) * MONTHS_ON_ONE_SIDE else "mixed"
