import contextlib
import io
import sys
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).parents[3]
sys.path.insert(0, str(ROOT / "skills/comprehensive-budget-review/scripts"))

from decision_analysis import DataProblem, Decision, Effect, Move  # noqa: E402


def lamps(**changes):
    """Two products: one sold for less than it costs, and one that earns."""
    groups = pd.DataFrame({"group": ["Desk", "Floor"], "sales": [800, 500], "cost": [1000, 400]})
    return Decision(**{"groups": groups, "avoidable": 100, **changes})


def option(table, name):
    return table.set_index("option").loc[name]


class WeighingOptions(unittest.TestCase):
    def test_a_result_taken_as_certain_is_pointed_out(self):
        for expected, move in ((True, Move(cost=-20, units=0)), (False, Move(cost=(-20, -10, 0), units=0)), (False, Move(units=-100))):
            with self.subTest(move), contextlib.redirect_stdout(io.StringIO()) as printed:
                lamps().compare({"Option": move})
            self.assertEqual("takes as certain" in printed.getvalue(), expected)

    def test_the_change_needed_reaches_the_margin_exactly(self):
        desk = lamps().needed().iloc[0]

        self.assertEqual((desk["group"], desk["margin"]), ("Desk", -200))
        self.assertEqual((desk["price_change_needed"], desk["cost_change_needed"]), (25, -20))
        self.assertEqual(desk["stopping_pays_from_avoidable"], 80)

        rise = lamps().needed(margin=20).iloc[0]["price_change_needed"]
        table = lamps().compare({"Raise the price": Move(price=rise, units=0), "Stop it": Move(units=-100, groups="Desk")})
        self.assertEqual((rise, option(table, "Raise the price")["margin"]), (56.2, round(1300 * 1.562 - 1400, 2)))

    def test_each_option_is_measured_against_changing_nothing(self):
        table = lamps().compare({
            "Raise the price": Move(price=25, units=-10, groups="Desk"),
            "Stop it": Move(units=-100, groups="Desk"),
        })

        self.assertEqual(option(table, "Change nothing")["profit_change"], 0)
        # 900 of sales and 900 of cost instead of 800 and 1,000.
        self.assertEqual(option(table, "Raise the price")["profit_change"], 200)
        self.assertEqual(option(table, "Raise the price")["margin"], 100)
        self.assertEqual(option(table, "Stop it")["profit_change"], 200)

    def test_costs_that_stay_and_linked_sales_can_make_stopping_a_loss(self):
        table = lamps(avoidable=60, linked_margin=100).compare({"Stop it": Move(units=-100, linked=-50, groups="Desk")})

        # 800 of sales and 50 of linked margin are lost, and only 600 of cost is saved.
        self.assertEqual(option(table, "Stop it")["profit_change"], -250)

    def test_worst_and_best_come_from_the_whole_range(self):
        result = option(lamps(avoidable=(50, 80, 100)).compare({"Stop it": Move(units=-100, groups="Desk")}), "Stop it")

        self.assertEqual((result["worst"], result["profit_change"], result["best"]), (-300, 0, 200))

    def test_one_payment_is_paid_back_by_the_yearly_gain(self):
        result = option(lamps().compare({"Redesign": Move(cost=-20, units=0, one_off=100, yearly_cost=50, groups="Desk")}), "Redesign")

        self.assertEqual((result["profit_change"], result["payback_months"]), (150, 8))

    def test_a_decision_without_products_compares_its_effects(self):
        hire = [Effect("sales won back", quantity=(0, 1000, 3000), profit_each=(0.4, 0.5, 0.6), yearly_cost=300), Effect("overtime saved", quantity=100)]
        result = option(Decision().compare({"Hire": hire}), "Hire")

        self.assertEqual((result["worst"], result["profit_change"], result["best"]), (-200, 300, 1600))
        points = Decision().tipping_points({"Hire": hire}, choice="Hire").set_index("assumption")
        self.assertEqual(points.loc["quantity that changes, sales won back", "tipping_point"], 400)

    def test_an_effect_adds_to_a_change_of_products(self):
        table = lamps().compare({"Stop it": [Move(units=-100, groups="Desk"), Effect("rent of the freed room", quantity=50)]})

        self.assertEqual(option(table, "Stop it")["profit_change"], 250)

    def test_each_option_keeps_what_it_assumed(self):
        table = lamps(avoidable=(50, 80, 100)).compare({"Raise the price": Move(price=12.3456, units=(-20, -10, 0), groups="Desk")})

        self.assertEqual(option(table, "Raise the price")["assumptions"], "percent of the cost that is avoidable: 50 / 80 / 100; percent change in units sold, Desk: -20 / -10 / 0; percent change in price, Desk: 12.35")

    def test_the_tipping_point_gives_both_options_the_same_profit(self):
        decision = lamps(avoidable=90)
        stop = Move(units=-100, groups="Desk")
        points = decision.tipping_points({"Stop it": stop}, choice="Stop it").set_index("assumption")

        self.assertEqual(points.loc["percent of the cost that is avoidable", "tipping_point"], 80)
        self.assertEqual(option(lamps(avoidable=80).compare({"Stop it": stop}), "Stop it")["profit_change"], 0)

    def test_the_same_avoidable_cost_applies_to_both_options(self):
        options = {"Raise the price": Move(price=10, units=-20, groups="Desk"), "Stop it": Move(units=-100, groups="Desk")}
        points = lamps(avoidable=100).tipping_points(options, choice="Stop it", against="Raise the price").set_index("assumption")
        tie = lamps(avoidable=points.loc["percent of the cost that is avoidable", "tipping_point"]).compare(options)

        self.assertAlmostEqual(option(tie, "Stop it")["profit_change"], option(tie, "Raise the price")["profit_change"], delta=1)

    def test_an_assumption_that_can_never_change_the_choice_says_so(self):
        points = lamps().tipping_points({"Raise the price": Move(price=30, units=-10, groups="Desk")}, choice="Raise the price").set_index("assumption")

        self.assertTrue(pd.isna(points.loc["percent change in units sold, Desk", "tipping_point"]))

    def test_it_stops_instead_of_guessing(self):
        with self.assertRaises(TypeError):
            Move(price=10)
        for problem, wrong in {
            "from the lowest": lambda: Move(units=(-5, -10, -20)),
            "can't be -120": lambda: Move(units=-120),
            "no group Table": lambda: lamps().compare({"Stop it": Move(units=-100, groups="Table")}),
            "one Move for each group": lambda: lamps().compare({"Twice": [Move(units=0, price=5), Move(units=-100, groups="Desk")]}),
            "give Decision its groups": lambda: Decision().compare({"Raise": Move(units=0, price=5)}),
            "Give avoidable": lambda: Decision(pd.DataFrame({"group": ["Desk"], "sales": [8], "cost": [5]})),
            "above zero": lambda: Decision(pd.DataFrame({"group": ["Desk"], "sales": [0], "cost": [5]}), avoidable=100),
        }.items():
            with self.subTest(problem), self.assertRaisesRegex(DataProblem, problem):
                wrong()


if __name__ == "__main__":
    unittest.main()
