"""The decision as a program uses it."""

from itertools import product

import pandas as pd

from .errors import DataProblem
from .options import LIMITS, WORDS, Move, Part, as_range

NOTHING = "Change nothing"
SHARED = "avoidable"


class Decision:
    """One decision, with what is sold today when its options change prices, costs or units.

    groups: group, sales and cost of twelve months, one row for each product, model or channel. Prices and costs of each unit follow from them.
    avoidable: percent of that cost that disappears when a unit is no longer made or bought. The rest, such as rent, stays. Always given with groups.
    linked_margin: the yearly margin of everything else the same customers buy.
    """

    def __init__(self, groups=None, avoidable=None, linked_margin=0):
        self._linked_margin = float(linked_margin)
        self._groups = None if groups is None else self._sold(groups)
        if groups is not None and avoidable is None:
            raise DataProblem("Give avoidable, the percent of the cost that disappears when a unit is no longer made or bought.")
        self._avoidable = as_range(100 if avoidable is None else avoidable, SHARED)

    @staticmethod
    def _sold(groups):
        missing = [column for column in ("group", "sales", "cost") if column not in groups]
        if missing:
            raise DataProblem(f"The groups lack the column {', '.join(missing)}.")
        table = groups.astype({"sales": float, "cost": float}).set_index("group")
        if table.empty or table.index.has_duplicates or not (table[["sales", "cost"]] > 0).all(axis=None):
            raise DataProblem("Give one row for each group, with sales and cost above zero.")
        return table[["sales", "cost"]]

    def needed(self, margin=0):
        """For each group: its margin now, the change of price or of cost that alone would bring it to `margin` percent, and the avoidable share of the cost from which stopping it raises profit. A margin of 0 covers the cost."""
        if self._groups is None:
            raise DataProblem("Only a decision with groups has a margin to reach.")
        if not 0 <= margin < 100:
            raise DataProblem("The margin to reach is a percentage from 0 to less than 100.")
        kept = 1 - margin / 100
        sales, cost = self._groups["sales"], self._groups["cost"]
        table = self._groups.assign(
            margin=sales - cost,
            margin_percent=(1 - cost / sales) * 100,
            price_change_needed=(cost / kept / sales - 1) * 100,
            cost_change_needed=(sales * kept / cost - 1) * 100,
            stopping_pays_from_avoidable=(sales / cost * 100).where(sales < cost),
        )
        return table.sort_values("margin").round(1).reset_index()

    def compare(self, options):
        """Each option next to changing nothing: its effect on the profit of one full year, with the worst and the best results its ranges allow, and everything it assumes. Prints the options that assume a change without a range."""
        rows = [{"option": NOTHING, "profit_change": 0.0, "worst": 0.0, "best": 0.0, **self._margins([], {}), "one_off": 0.0, "payback_months": None, "assumptions": "none"}]
        for name, moves in self._checked(options).items():
            expected = self._expected(moves)
            results = [self._change(moves, values) for values in self._corners(moves)]
            change = self._change(moves, expected)
            one_off = sum(expected[index, "one_off"] for index in range(len(moves)))
            rows.append({
                "option": name,
                "profit_change": round(change, 2),
                "worst": round(min(results), 2),
                "best": round(max(results), 2),
                **self._margins(moves, expected),
                "one_off": one_off,
                "payback_months": round(one_off / change * 12, 1) if one_off and change > 0 else None,
                "assumptions": self._assumed(moves),
            })
            certain = [self._describe(moves, key) for key in expected if key != SHARED and expected[key] and self._range(moves, key).is_certain and key[1] not in ("price", "profit_each") and not (key[1] == "units" and expected[key] == -100)]
            if certain:
                print(f'"{name}" takes as certain: {"; ".join(certain)}. Unless a record proves it, give it a range.')
        return pd.DataFrame(rows)

    def tipping_points(self, options, choice, against=NOTHING):
        """How far each assumption of the chosen option can move, alone, before the other one gives the same profit."""
        checked = {NOTHING: [], **self._checked(options)}
        unknown = [name for name in (choice, against) if name not in checked]
        if unknown or choice == against:
            raise DataProblem(f"Compare two different options of these: {', '.join(checked)}.")
        chosen, other = checked[choice], checked[against]
        expected, baseline = self._expected(chosen), self._expected(other)
        rows = []
        for key in self._keys(chosen) or [SHARED]:
            assumed = expected[key]
            if key != SHARED and (key[1] == "one_off" or (assumed == 0 and self._range(chosen, key).is_certain and key[1] not in ("units", "quantity"))):
                continue

            def lead(value):
                shared = {SHARED: value} if key == SHARED else {}
                return self._change(chosen, {**expected, key: value}) - self._change(other, {**baseline, **shared})

            slope = lead(assumed + 1) - lead(assumed)
            point = None if abs(slope) < 1e-9 else assumed - lead(assumed) / slope
            least, most = LIMITS[SHARED if key == SHARED else key[1]]
            reachable = point is not None and (least is None or point >= least) and (most is None or point <= most)
            rows.append({
                "assumption": self._describe(chosen, key),
                "assumed": assumed,
                "tipping_point": round(point, 2 if key != SHARED and key[1] == "profit_each" else 1) if reachable else None,
                "inside_range": bool(reachable and self._range(chosen, key).low <= point <= self._range(chosen, key).high),
                "meaning": self._meaning(choice, against, lead, point if reachable else None, assumed),
            })
        return pd.DataFrame(rows)

    def _change(self, moves, values):
        """What the parts of an option add to a year's profit."""
        return sum(
            part.profit(
                {name: values[index, name] for name in part.assumptions()},
                None if self._groups is None else self._groups.loc[self._names(part)].sum(),
                self._linked_margin,
                values[SHARED],
            )
            for index, part in enumerate(moves)
        )

    def _after(self, moves, values):
        sold = self._groups.copy()
        for index, move in enumerate(moves):
            if not isinstance(move, Move):
                continue
            names, units = self._names(move), 1 + values[index, "units"] / 100
            sold.loc[names, "sales"] *= (1 + values[index, "price"] / 100) * units
            sold.loc[names, "cost"] *= (1 + values[index, "cost"] / 100) * units
        return sold.sum()

    def _margins(self, moves, values):
        """The margin of the groups after the change. A decision without groups has none."""
        if self._groups is None:
            return {}
        after = self._after(moves, values)
        return {
            "margin": round(after["sales"] - after["cost"], 2),
            "margin_percent": round((1 - after["cost"] / after["sales"]) * 100, 1) if after["sales"] else None,
        }

    def _assumed(self, moves):
        """Every assumption of an option in words, as low / expected / high."""
        return "; ".join(f"{self._describe(moves, key)}: {self._range(moves, key)}" for key in self._keys(moves) if self._range(moves, key) != as_range(0, "quantity"))

    def _checked(self, options):
        if not options or NOTHING in options:
            raise DataProblem(f'Give the options besides "{NOTHING}", which is always in the comparison.')
        checked = {name: [moves] if isinstance(moves, Part) else list(moves) for name, moves in options.items()}
        for name, moves in checked.items():
            touched = [group for move in moves for group in self._names(move)]
            if not moves or len(touched) != len(set(touched)):
                raise DataProblem(f'"{name}" needs at least one part, and at most one Move for each group.')
            if sum(move.linked.low for move in moves if isinstance(move, Move)) < -100:
                raise DataProblem(f'"{name}" loses more than all of the linked margin. Give linked once, on one move, for the whole option.')
        return checked

    def _names(self, move):
        if self._groups is None:
            if isinstance(move, Move):
                raise DataProblem("A Move changes groups of products, so give Decision its groups. Use an Effect for anything else.")
            return []
        names = list(self._groups.index) if move.groups is None else list(move.groups)
        unknown = [name for name in names if name not in self._groups.index]
        if unknown:
            raise DataProblem(f"There is no group {', '.join(map(str, unknown))}. There are {', '.join(map(str, self._groups.index))}.")
        return names

    def _range(self, moves, key):
        return self._avoidable if key == SHARED else getattr(moves[key[0]], key[1])

    def _keys(self, moves):
        shared = [SHARED] if any(isinstance(move, Move) for move in moves) else []
        return [*shared, *((index, name) for index, move in enumerate(moves) for name in move.assumptions())]

    def _expected(self, moves):
        return {SHARED: self._avoidable.expected, **{key: self._range(moves, key).expected for key in self._keys(moves)}}

    def _corners(self, moves):
        """Every combination of the lowest and highest values. The result is linear in each one, so its extremes are among them."""
        keys = self._keys(moves)
        ends = [sorted({self._range(moves, key).low, self._range(moves, key).high}) for key in keys]
        return ({SHARED: self._avoidable.expected, **dict(zip(keys, values))} for values in product(*ends))

    def _describe(self, moves, key):
        return WORDS[SHARED] if key == SHARED else moves[key[0]].describe(key[1])

    @staticmethod
    def _meaning(choice, against, lead, point, assumed):
        ahead, behind = (choice, against) if lead(assumed) > 0 else (against, choice)
        if point is None:
            return f'"{ahead}" gives more at any possible value.'
        return f'"{ahead}" gives more until this {"falls" if point < assumed else "rises"} to {point:,.2f}. Past it, "{behind}" does.'
