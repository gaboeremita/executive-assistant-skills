import sys
import contextlib
import io
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[3]
sys.path[:0] = [str(Path(__file__).parent), str(ROOT / "skills/comprehensive-budget-review/scripts")]

from budget_analysis import BudgetAnalysis, DataProblem, read_all  # noqa: E402
from companies import nordlys, table, trailmaker  # noqa: E402


def row(frame, **values):
    for column, value in values.items():
        frame = frame[frame[column] == value]
    assert len(frame) == 1, frame
    return frame.iloc[0]


def earlier(table):
    return table.assign(month=[str(pd.Period(month) - 12) for month in table["month"]])


class Comparing(unittest.TestCase):
    def test_totals_follow_the_account_tree_and_convert_only_money(self):
        lines = BudgetAnalysis(**trailmaker()).compare(["Net Sales", "Operating Profit", "Bikes", "Employees"])

        # West sells 830 a month in dollars, and Berlin 1,010 euros at half a euro per dollar.
        self.assertEqual(row(lines, line="Net Sales")["actual"], 12 * (830 + 2020))
        self.assertEqual(row(lines, line="Operating Profit")["budget"], 12 * (50 + 100))
        self.assertEqual(row(lines, line="Bikes")["actual"], 12 * 18)
        self.assertEqual(row(lines, line="Employees")["actual"], 7)

    def test_the_verdict_says_what_the_difference_does_to_profit(self):
        lines = BudgetAnalysis(**trailmaker()).compare(["Gross Sales", "Salaries", "Rent", "Bikes"])

        self.assertEqual(row(lines, line="Gross Sales")["verdict"], "unfavorable")
        self.assertEqual(row(lines, line="Salaries")["verdict"], "favorable")
        self.assertEqual(row(lines, line="Rent")["verdict"], "on budget")
        self.assertEqual(row(lines, line="Bikes")["verdict"], "neither")

    def test_a_smaller_loss_than_planned_is_an_improvement(self):
        result = row(BudgetAnalysis(**nordlys()).compare(["Result"]), line="Result")

        self.assertEqual((result["budget"], result["actual"]), (-20.0, -15.4))
        self.assertEqual((result["percent"], result["verdict"]), (23.0, "favorable"))

    def test_gaps_that_cancel_out_are_shown(self):
        offsets = row(BudgetAnalysis(**trailmaker()).offsets(["Net Sales"]), line="Net Sales")

        self.assertEqual((offsets["favorable"], offsets["unfavorable"], offsets["net"]), (12 * 120, 12 * -120, 0))

    def test_only_differences_past_both_limits_are_flagged(self):
        analysis = BudgetAnalysis(**trailmaker())

        flagged = analysis.beyond_threshold(percent=5, amount=60)
        self.assertEqual(set(zip(flagged["unit"], flagged["line"])), {("West", "Gross Sales"), ("West", "Cost of Goods")})
        self.assertTrue(analysis.beyond_threshold(percent=50, amount=60).empty)

    def test_last_year_needs_the_same_months(self):
        with self.assertRaisesRegex(DataProblem, "actual has no figures for 2024-07"):
            BudgetAnalysis(**trailmaker()).against_last_year(["Net Sales"])

    def test_last_year_stands_next_to_the_same_month(self):
        given = trailmaker()
        figures, rates = given["figures"], given["rates"]
        before = earlier(figures).assign(amount=lambda rows: rows["amount"] * 2)
        analysis = BudgetAnalysis(**trailmaker(figures=pd.concat([figures, before]), rates=pd.concat([rates, earlier(rates)])))

        budget = analysis.compare(["Net Sales"], by=["unit", "month"])
        both = budget.merge(analysis.against_last_year(["Net Sales"], by=["unit", "month"]), on=["unit", "month", "actual"])
        self.assertEqual(len(both), len(budget))
        self.assertTrue((both["last_year"] == both["actual"] * 2).all())


class Explaining(unittest.TestCase):
    def test_sales_split_into_units_and_price(self):
        split = row(BudgetAnalysis(**trailmaker()).split_by_quantity("Gross Sales", "Bikes", by="unit"), unit="West")

        # Two bikes fewer at 100 each, and 10 more for each of the 8 sold.
        self.assertEqual((split["from_quantity"], split["from_rate"]), (12 * -200, 12 * 80))

    def test_a_unit_without_a_budgeted_quantity_is_left_unsplit(self):
        given = trailmaker()
        figures = given["figures"]
        given["figures"] = figures[~((figures["unit"] == "West") & (figures["account"] == 11) & (figures["scenario"] == "Budget"))]

        split = row(BudgetAnalysis(**given).split_by_quantity("Gross Sales", "Bikes", by="unit"), unit="West")
        self.assertEqual((split["from_quantity"], split["from_rate"], split["not_split"]), (0, 0, 12 * -120))

    def test_the_bridge_goes_from_the_budgeted_profit_to_the_actual_one(self):
        steps = BudgetAnalysis(**trailmaker()).profit_bridge("Gross Sales", "Cost of Goods", "Operating Expenses", units="Bikes", to="Operating Profit")

        amounts = dict(zip(steps["step"], steps["amount"]))
        self.assertEqual(amounts["Units sold"], 12 * (-200 + 120))
        self.assertEqual(amounts["Prices and product mix"], 12 * (80 + 100))
        self.assertEqual(amounts["Cost of each unit"], 12 * (-40 - 60))
        self.assertEqual(amounts["Other sales and cost items"], 12 * 20)
        self.assertEqual(steps["amount"].iloc[:-1].sum(), steps["amount"].iloc[-1])

    def test_a_company_that_counts_no_units_gets_a_bridge_too(self):
        steps = BudgetAnalysis(**nordlys()).profit_bridge("Turnover", "Materials", "Overheads")

        self.assertEqual(list(steps["step"]), ["Budgeted result", "Turnover", "Materials", "Research", "Actual result"])
        self.assertEqual(list(steps["amount"]), [-20.0, -2.1, 0.7, 6.0, -15.4])

    def test_timing_tells_a_lasting_gap_from_one_that_came_back(self):
        lasting = BudgetAnalysis(**trailmaker()).patterns(["Net Sales"], by="unit")
        self.assertEqual(set(lasting["pattern"]), {"lasting"})

        patterns = BudgetAnalysis(**nordlys()).patterns(["Staff", "Research"])
        self.assertEqual(row(patterns, line="Staff")["pattern"], "reversed")
        self.assertEqual(row(patterns, line="Research")["pattern"], "one month")
        self.assertEqual(row(patterns, line="Research")["largest_month"], "2026-03")


class LookingAhead(unittest.TestCase):
    def test_the_rest_of_the_year_follows_each_view(self):
        ends = BudgetAnalysis(**nordlys()).outlook(["Turnover"], year=("2026-01", "2026-12"))

        # Four months brought 379 against 400, in kroner at 10 for a pound.
        self.assertEqual(set(ends["scenario"]), {"Rest on budget", "Gap continues"})
        self.assertAlmostEqual(row(ends, scenario="Rest on budget")["full_year"], 117.9)
        self.assertAlmostEqual(row(ends, scenario="Gap continues")["full_year"], 113.7)

    def test_unknown_rates_are_held_and_said_so(self):
        analysis = BudgetAnalysis(**nordlys())
        ends = analysis.rate_sensitivity(["Turnover"], year=("2026-01", "2026-12"), percent=10)

        on_budget = ends[ends["scenario"] == "Rest on budget"].set_index("exchange_rates")["full_year"]
        # Only the six months without a rate move: 60 of the 117.90 pounds.
        self.assertAlmostEqual(on_budget["Currencies 10% weaker"], 57.9 + 60 / 1.1, places=2)
        self.assertTrue(analysis.limits().empty)

    def test_a_finished_year_has_no_outlook(self):
        with self.assertRaisesRegex(DataProblem, "needs no outlook"):
            BudgetAnalysis(**trailmaker()).outlook(["Net Sales"], year=("2025-07", "2026-06"))


class RefusingBadData(unittest.TestCase):
    def test_says_how_to_give_a_period_and_a_percentage(self):
        analysis = BudgetAnalysis(**nordlys())
        with self.assertRaisesRegex(DataProblem, "first and the last month"):
            analysis.rate_sensitivity(["Turnover"], year=2026, percent=5)
        with self.assertRaisesRegex(DataProblem, "one percentage at a time"):
            analysis.rate_sensitivity(["Turnover"], year=("2026-01", "2026-12"), percent=[5, 10])

    def assert_refused(self, message, **changes):
        with self.assertRaisesRegex(DataProblem, message):
            BudgetAnalysis(**trailmaker(**changes))

    def test_repeated_rows(self):
        figures = trailmaker()["figures"]
        self.assert_refused("Total the amounts", figures=pd.concat([figures, figures.head(1)]))

    def test_totals_posted_next_to_their_parts(self):
        figures = trailmaker()["figures"]
        self.assert_refused("The accounts 7 have amounts of their own", figures=pd.concat([figures, figures.head(1).assign(account=7)]))

    def test_a_rate_missing_between_known_ones(self):
        rates = trailmaker()["rates"]
        self.assert_refused("EUR for 2025-09 is missing", rates=rates[rates["month"] != "2025-09"])

    def test_a_rate_that_does_not_say_which_way_it_goes(self):
        self.assert_refused("by the way it goes", rates=trailmaker()["rates"].rename(columns={"currency_per_reporting": "rate"}))

    def test_the_rates_used_are_told_in_words(self):
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            BudgetAnalysis(**nordlys())
        self.assertIn("1 GBP = 10 NOK", printed.getvalue())

    def test_a_month_without_a_budget(self):
        figures = trailmaker()["figures"]
        self.assert_refused("budget has no figures for 2026-06", figures=figures[(figures["month"] != "2026-06") | (figures["scenario"] == "Actual")])

    def test_a_unit_without_a_budget_is_named(self):
        figures = trailmaker()["figures"]
        limits = BudgetAnalysis(**trailmaker(figures=figures[(figures["unit"] == "West") | (figures["scenario"] == "Actual")])).limits()
        self.assertIn("Berlin has results without a budget", limits["note"].iloc[0])

    def test_a_unit_without_costs_the_rest_record_is_named(self):
        figures = trailmaker()["figures"]
        north, south = (figures[figures["unit"] == "West"].assign(unit=unit) for unit in ("North", "South"))
        unpaid = figures[(figures["unit"] == "West") & (figures["account"] != 8)]

        limits = BudgetAnalysis(**trailmaker(figures=pd.concat([north, south, unpaid]))).limits()
        self.assertEqual(len(limits), 1)
        self.assertRegex(limits["note"].iloc[0], "^West has no results in accounts that most other units use: Salaries")

    def test_costs_the_year_before_lacked_are_told(self):
        figures = trailmaker()["figures"]
        rates = trailmaker()["rates"]
        before = earlier(figures)
        paid_later = before[~((before["unit"] == "West") & (before["account"] == 8) & (before["month"] < "2025-01"))]

        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            BudgetAnalysis(**trailmaker(figures=pd.concat([figures, paid_later]), rates=pd.concat([rates, earlier(rates)]))).against_last_year(["Net Income"], by="unit")
        self.assertEqual(
            printed.getvalue().splitlines()[-1],
            "West: -900 USD of its profit comes from accounts and months without results in the year before, mostly Salaries (-900).",
        )


class Paging(unittest.TestCase):
    def setUp(self):
        self.rows = table("id amount", *((number, number * 2) for number in range(450)))

    def query(self, sql, database):
        self.assertEqual(database, "books")
        if "count(*)" in sql:
            return pd.DataFrame({"row_count": [len(self.rows)]})
        limit, offset = (int(sql.split(word)[1].split()[0]) for word in ("LIMIT", "OFFSET"))
        return self.rows.iloc[offset : offset + limit].reset_index(drop=True)

    def test_every_row_arrives(self):
        rows = read_all(self.query, "SELECT id, amount FROM sales;", order_by=["id"], database="books")
        self.assertEqual((len(rows), rows["amount"].sum()), (450, self.rows["amount"].sum()))

    def test_rows_that_fit_in_one_page_need_no_order(self):
        sent = []

        def query(sql):
            sent.append(sql)
            return pd.DataFrame({"row_count": [450]}) if "count(*)" in sql else self.rows

        self.assertEqual(len(read_all(query, "SELECT id, amount FROM sales", page_size=1000)), 450)
        self.assertEqual(sent[1], "SELECT id, amount FROM sales")
        with self.assertRaisesRegex(DataProblem, "order_by"):
            read_all(query, "SELECT id, amount FROM sales")

    def test_rows_that_cannot_be_told_apart_are_refused(self):
        self.rows["id"] = 1
        with self.assertRaisesRegex(DataProblem, "share the same id"):
            read_all(self.query, "SELECT id, amount FROM sales", order_by=["id"], database="books")


if __name__ == "__main__":
    unittest.main()
