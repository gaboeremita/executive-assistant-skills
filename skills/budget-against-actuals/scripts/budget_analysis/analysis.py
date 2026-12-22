"""The analysis as a program uses it."""

import pandas as pd

from . import comparison, drivers, outlook, timing
from .accounts import AccountTree
from .checks import limits_of, new_since, require_months
from .currency import rates_in_words
from .errors import DataProblem
from .ledger import Ledger
from .months import as_period


class BudgetAnalysis:
    """Actual results against the budget, for one period of a company.

    figures: month, unit, account, scenario, currency, amount, and any other column to split by.
    accounts: account, parent, name, operator, kind.
    period: the first and the last month, such as ("2025-07", "2026-06").
    profit: the account that decides what is good, such as net income.
    rates: month, currency and currency_per_reporting or reporting_per_currency, for amounts in other currencies.

    Accounts are given by name or number. Every method returns a table. Prints the exchange rates it used, in words.
    """

    def __init__(self, figures, accounts, period, profit, reporting_currency, rates=None):
        self._everything = Ledger(figures, AccountTree(accounts), rates, reporting_currency)
        self._reporting_currency = reporting_currency
        self._months = as_period(period)
        self._period = self._everything.within(self._months)
        self._tree = self._everything.tree
        self._profit = self._tree.find(profit)
        for scenario in ("actual", "budget"):
            require_months(self._everything, scenario, self._months)
        used_rates = rates_in_words(self._period.rows, reporting_currency)
        if used_rates:
            print(used_rates)

    def limits(self):
        """What the data lacks: held exchange rates, results or budget without the other, and units without accounts the rest use. Empty when it lacks nothing."""
        return limits_of(self._period, self._profit, self._reporting_currency)

    def compare(self, lines, by=()):
        """Each line's actual amount, budget, difference, percentage and verdict, in total or by unit, month or another column."""
        return self._readable(comparison.compare(self._period, self._find(lines), self._profit, self._columns(by)))

    def against_last_year(self, lines, by=()):
        """The same lines next to the same months of the year before. Prints what the year before had no results for."""
        months = self._months - 12
        require_months(self._everything, "actual", months)
        before = self._everything.within(months)
        for note in new_since(self._period, before, self._profit, self._reporting_currency):
            print(note)
        return self._readable(comparison.compare(self._period, self._find(lines), self._profit, self._columns(by), base="last_year", ledger_of_base=before.a_year_later()))

    def beyond_threshold(self, percent, amount, by=("unit",)):
        """The months and accounts that pass the company's own limits for an explanation, largest first."""
        table, compared = comparison.beyond_threshold(self._period, self._profit, percent, amount, self._columns(by))
        print(f"{len(table)} of {compared} combinations of month, account and {', '.join(self._columns(by)) or 'company'} pass {percent}% and {amount:,} {self._reporting_currency}, among the accounts that make up {self._tree.name(self._profit)}.")
        return table

    def offsets(self, lines, by="unit"):
        """How much of each line's difference helped and how much hurt before they cancelled out."""
        return comparison.offsets(self.compare(lines, by=[by]), by)

    def largest_impacts(self, by=()):
        """The accounts by how much they moved profit, largest first."""
        return self._readable(drivers.largest_impacts(self._period, self._profit, self._columns(by)))

    def split_by_quantity(self, line, quantity, by=()):
        """A difference split into the part from the quantity, such as units or employees, and the part from the amount of each one.

        A split in total also counts a move between units with different averages as price or pay, and prints that.
        """
        if not self._columns(by) and self._period.rows["unit"].nunique() > 1:
            print("Split as one company, so a move between units with different averages counts as price or pay. Add up the split by unit to leave that out.")
        table = drivers.split_by_quantity(self._period, self._tree.find(line), self._tree.find(quantity), self._columns(by))
        return self._readable(table).round(2)

    def profit_bridge(self, sales, product_cost, expenses, units=None, to=None, smallest_share=5):
        """The steps from the budgeted profit to the actual one, for a waterfall chart. `to` is the profit line it explains."""
        profit = self._profit if to is None else self._tree.find(to)
        find = self._tree.find
        return drivers.profit_bridge(self._period, profit, find(sales), find(product_cost), find(expenses), None if units is None else find(units), smallest_share=smallest_share)

    def by_month(self, lines):
        """Each line month by month, with its running difference."""
        return pd.concat([timing.by_month(self._period, line, self._profit) for line in self._find(lines)], ignore_index=True)

    def patterns(self, lines, by=()):
        """Whether each difference is lasting, came from one month, was reversed later or is mixed."""
        return timing.patterns(self._period, self._find(lines), self._profit, self._columns(by))

    def outlook(self, lines, year):
        """How a year still going on would end, for each line, under each view of the remaining months."""
        months = as_period(year)
        table = outlook.full_year(self._everything, self._find(lines), self._profit, months)
        closed = outlook.closed_months(self._everything, months)
        print(f"Results are closed until {closed[-1]}.")
        if "Company forecast" not in set(table["scenario"]):
            print("The figures have no company forecast for every remaining month.")
        for note in limits_of(self._everything.within(months), self._profit, self._reporting_currency).query("about == 'exchange rate'")["note"]:
            print(note)
        return table

    def rate_sensitivity(self, lines, year, percent):
        """The outlook with the exchange rates still unknown moved by one percentage, such as 5, each way."""
        if not isinstance(percent, (int, float)):
            raise DataProblem(f"Give one percentage at a time, such as percent=5. This came: {percent!r}.")
        return outlook.rate_sensitivity(self._everything, self._find(lines), self._profit, as_period(year), percent)

    def _find(self, lines):
        return [self._tree.find(line) for line in ([lines] if isinstance(lines, str) else lines)]

    def _columns(self, by):
        by = [by] if isinstance(by, str) else list(by or ())
        splits = [column for column in self._everything.rows.columns if column not in ("amount", "value", "rate_is_held", "kind", "scenario")]
        unknown = [column for column in by if column not in splits]
        if unknown:
            raise DataProblem(f"The figures can't be split by {', '.join(unknown)}. They can by {', '.join(splits)}.")
        return by

    @staticmethod
    def _readable(table):
        return table.assign(month=table["month"].astype(str)) if "month" in table else table
