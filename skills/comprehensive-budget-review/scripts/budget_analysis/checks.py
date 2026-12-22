"""Stops the analysis when its parts don't add up, and says what the data lacks."""

import pandas as pd

from .errors import DataProblem


def require_sum(what, parts, whole):
    if abs(parts - whole) > 0.01 + abs(whole) * 1e-9:
        raise DataProblem(f"Adding up {what} gives {parts:,.2f}, and the total is {whole:,.2f}. Report this as an error of the analysis.")


def require_months(ledger, scenario, months):
    present = set(ledger.rows.loc[ledger.rows["scenario"] == scenario, "month"])
    missing = [str(month) for month in months if month not in present]
    if missing:
        raise DataProblem(f"The {scenario} has no figures for {', '.join(missing)}. Choose a period that has them.")


def limits_of(ledger, profit, reporting_currency):
    """What a reader should know about the data before trusting the comparison."""
    rows = ledger.rows
    notes = []

    held = rows[rows["rate_is_held"]]
    for currency, months in held.groupby("currency")["month"]:
        notes.append(("exchange rate", f"{currency} from {months.min()} uses its last known rate to {reporting_currency}, because later ones are unknown."))

    compared = rows[rows["scenario"].isin(["actual", "budget"])]
    months = {scenario: part.groupby("unit")["month"].agg(set).to_dict() for scenario, part in compared.groupby("scenario")}
    for unit in sorted(compared["unit"].unique()):
        actual, budget = (months.get(scenario, {}).get(unit, set()) for scenario in ("actual", "budget"))
        if actual - budget:
            notes.append(("coverage", f"{unit} has results without a budget in {_listed(actual - budget)}."))
        if budget - actual:
            notes.append(("coverage", f"{unit} has a budget without results in {_listed(budget - actual)}."))

    used = {scenario: set(part["account"]) for scenario, part in compared.groupby("scenario")}
    for scenario, other in (("actual", "budget"), ("budget", "actual")):
        only = used.get(scenario, set()) - used.get(other, set())
        if only:
            names = ", ".join(sorted(ledger.tree.name(account) for account in only))
            notes.append(("accounts", f"These have {'results' if scenario == 'actual' else 'a budget'} and no {'budget' if scenario == 'actual' else 'results'}: {names}."))

    for unit, lacking in _missing_from_units(ledger, profit).items():
        names = ", ".join(ledger.tree.name(account) for account in lacking)
        notes.append(("missing accounts", f"{unit} has no results in accounts that most other units use: {names}. Its profit can't be compared with theirs until someone explains why."))

    return pd.DataFrame(notes, columns=["about", "note"])


def new_since(ledger, before, profit, reporting_currency):
    """For each unit, what the accounts and months without results in the year before did to its profit."""
    results = _results(ledger, profit)
    earlier = _results(before, profit)
    known = set(zip(earlier["unit"], earlier["account"], earlier["month"] + 12))
    new = results[[key not in known for key in zip(results["unit"], results["account"], results["month"])]]

    notes = []
    for unit, rows in new.groupby("unit"):
        by_account = rows.groupby("account")["effect"].sum().sort_values(key=abs, ascending=False)
        largest = ledger.tree.name(by_account.index[0])
        notes.append(
            f"{unit}: {by_account.sum():+,.0f} {reporting_currency} of its profit comes from accounts and months without results in the year before, "
            f"mostly {largest} ({by_account.iloc[0]:+,.0f})."
        )
    return notes


def _missing_from_units(ledger, profit):
    """The accounts behind profit that more than half of the units use and one lacks, the largest first."""
    results = _results(ledger, profit)
    users = results.groupby("account")["unit"].agg(set)
    units = sorted(results["unit"].unique())
    size = results.groupby("account")["effect"].sum().abs().sort_values(ascending=False)
    shared = [account for account in size.index if len(users[account]) > len(units) / 2]
    lacking = {unit: [account for account in shared if unit not in users[account]] for unit in units}
    return {unit: accounts for unit, accounts in lacking.items() if accounts}


def _results(ledger, profit):
    """The actual rows that reach profit, with what each did to it."""
    signs = ledger.tree.signs_under(profit)
    rows = ledger.rows[ledger.rows["scenario"] == "actual"]
    effect = rows["value"] * rows["account"].map(signs).fillna(0).astype(float)
    return rows.assign(effect=effect)[effect != 0]


def _listed(months):
    return ", ".join(str(month) for month in sorted(months))
