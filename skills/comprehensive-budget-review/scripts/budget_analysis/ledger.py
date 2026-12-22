"""The company's figures with their accounts: every total comes from here."""

import pandas as pd

from .accounts import as_key
from .currency import convert
from .errors import DataProblem
from .months import as_months

REQUIRED = ("month", "unit", "account", "scenario", "currency", "amount")
SCENARIOS = ("actual", "budget", "forecast")


class Ledger:
    """`figures` has one row per month, unit, account and scenario, with the
    amount in the unit's own currency. Any other column, such as department, is
    one more way to split them.
    """

    def __init__(self, figures, tree, rates, reporting_currency):
        figures = self._checked(figures, tree)
        self.tree = tree
        self.rows = convert(figures.assign(kind=figures["account"].map(tree.kind)), rates, reporting_currency)

    @classmethod
    def of(cls, rows, tree):
        """A ledger of rows that another one already checked and converted."""
        ledger = cls.__new__(cls)
        ledger.tree = tree
        ledger.rows = rows
        return ledger

    def within(self, months):
        return self.of(self.rows[self.rows["month"].isin(months)], self.tree)

    def a_year_later(self):
        """The same rows with the months of the next year, to stand next to them."""
        return self.of(self.rows.assign(month=self.rows["month"] + 12), self.tree)

    def total(self, account, scenario, by=()):
        """The account's total, or one for each group. A level is averaged over the months."""
        by = list(by)
        signs = {key: sign for key, sign in self.tree.signs_under(account).items() if sign != 0}
        rows = self.rows[(self.rows["scenario"] == scenario) & self.rows["account"].isin(signs)]
        signed = rows.assign(value=rows["value"] * rows["account"].map(signs).astype(float))
        if self.tree.kind(account) != "level":
            return signed.groupby(by)["value"].sum() if by else float(signed["value"].sum())

        months = signed["month"].nunique()
        if months == 0:
            return pd.Series(dtype=float) if by else 0.0
        if "month" in by:
            return signed.groupby(by)["value"].sum()
        return signed.groupby(by)["value"].sum() / months if by else float(signed["value"].sum() / months)

    def _checked(self, figures, tree):
        missing = [column for column in REQUIRED if column not in figures.columns]
        if missing:
            raise DataProblem(f"The figures lack the columns {', '.join(missing)}.")
        if figures.empty:
            raise DataProblem("The query for the figures returned no rows.")
        blank = [column for column in REQUIRED if figures[column].isna().any()]
        if blank:
            raise DataProblem(f"Some figures have no {', '.join(blank)}.")

        amounts = pd.to_numeric(figures["amount"], errors="coerce")
        if amounts.isna().any():
            raise DataProblem("Some amounts are text. Return them as numbers.")

        figures = figures.assign(
            month=as_months(figures["month"]),
            account=figures["account"].map(as_key),
            scenario=figures["scenario"].astype(str).str.lower(),
            amount=amounts,
        )
        unknown = set(figures["scenario"]) - set(SCENARIOS)
        if unknown:
            raise DataProblem(f"A scenario is one of {', '.join(SCENARIOS)}, and these came: {', '.join(sorted(unknown))}. Rename them in the query.")
        strangers = sorted(set(figures["account"]) - {key for key in set(figures["account"]) if key in tree})
        if strangers:
            raise DataProblem(f"The figures use accounts that the account tree lacks: {', '.join(strangers)}.")

        groups = [column for column in figures.columns if column != "amount"]
        if figures.duplicated(groups).any():
            raise DataProblem(f"Several rows share the same {', '.join(groups)}. Total the amounts in the query.")
        totals = sorted({key for key in set(figures["account"]) if tree.children(key)})
        if totals:
            raise DataProblem(
                f"The accounts {', '.join(totals)} have amounts of their own and accounts below them. "
                "Leave their rows out when they are totals. Otherwise, give their own amounts an account below them."
            )
        return figures
