"""What an option assumes. Each assumption is one value, or a range as (low, expected, high)."""

from dataclasses import dataclass, fields

from .errors import DataProblem

LIMITS = {
    "price": (-100, None),
    "cost": (-100, None),
    "units": (-100, None),
    "linked": (-100, None),
    "quantity": (None, None),
    "profit_each": (None, None),
    "yearly_cost": (0, None),
    "one_off": (0, None),
    "avoidable": (0, 100),
}
WORDS = {
    "price": "percent change in price",
    "cost": "percent change in cost of each unit",
    "units": "percent change in units sold",
    "linked": "percent change in linked margin",
    "quantity": "quantity that changes",
    "profit_each": "profit from each one",
    "yearly_cost": "yearly cost",
    "one_off": "one-off cost",
    "avoidable": "percent of the cost that is avoidable",
}


@dataclass(frozen=True)
class Range:
    low: float
    expected: float
    high: float

    @property
    def is_certain(self):
        return self.low == self.high

    def __str__(self):
        values = (self.expected,) if self.is_certain else (self.low, self.expected, self.high)
        return " / ".join(f"{round(value, 2):,}" for value in values)


class Part:
    """One part of an option. Every field is an assumption, except the ones that say what it is about."""

    ABOUT = ()

    def __post_init__(self):
        for name in self.assumptions():
            object.__setattr__(self, name, as_range(getattr(self, name), name))

    def assumptions(self):
        return [item.name for item in fields(self) if item.name not in self.ABOUT]

    def describe(self, name):
        return WORDS[name] + (f", {self.subject}" if self.subject else "")


@dataclass(frozen=True)
class Move(Part):
    """One change to some groups of products, or to all of them.

    units: percent more or fewer units sold. Always given, because every change can move sales.
    price, cost: percent of change in the price, and in the cost of each unit.
    linked: percent of change in the margin of what the same customers also buy.
    yearly_cost, one_off: money the change costs each year, and once.
    """

    ABOUT = ("groups",)

    units: object
    price: object = 0
    cost: object = 0
    linked: object = 0
    yearly_cost: object = 0
    one_off: object = 0
    groups: tuple | None = None

    def __post_init__(self):
        if isinstance(self.groups, str):
            object.__setattr__(self, "groups", (self.groups,))
        super().__post_init__()

    @property
    def subject(self):
        return "" if self.groups is None else ", ".join(map(str, self.groups))

    def profit(self, given, now, linked_margin, avoidable):
        """What it adds to a year's profit. Units that are no longer sold only save the avoidable part of their cost."""
        sales = now["sales"] * (1 + given["price"] / 100) * (1 + given["units"] / 100)
        cost = now["cost"] * (1 + given["cost"] / 100) * (1 + given["units"] / 100 * avoidable / 100)
        return sales - cost - (now["sales"] - now["cost"]) + linked_margin * given["linked"] / 100 - given["yearly_cost"]


@dataclass(frozen=True)
class Effect(Part):
    """One result of a change that isn't about the price, the cost or the units of products, such as a job, a rule or a campaign.

    name: what changes, such as "sales won back".
    quantity: how much of it a year, in money, customers, hours or anything else that can be counted. Negative for a loss.
    profit_each: the profit that each one leaves, such as 0.4 for sales with a margin of 40 percent, or 1 for money that is saved.
    yearly_cost, one_off: money the change costs each year, and once.
    """

    ABOUT = ("name",)

    name: str
    quantity: object
    profit_each: object = 1
    yearly_cost: object = 0
    one_off: object = 0

    groups = ()

    @property
    def subject(self):
        return self.name

    def profit(self, given, now, linked_margin, avoidable):
        """What it adds to a year's profit."""
        return given["quantity"] * given["profit_each"] - given["yearly_cost"]


def as_range(value, name):
    values = tuple(value) if isinstance(value, (tuple, list)) else (value,) * 3
    if len(values) != 3 or not all(isinstance(each, (int, float)) for each in values):
        raise DataProblem(f"{name} takes one number, or (low, expected, high).")
    low, expected, high = values
    if not low <= expected <= high:
        raise DataProblem(f"The range of {name} goes from the lowest number to the highest, with the expected one between them: {values}.")
    least, most = LIMITS[name]
    if (least is not None and low < least) or (most is not None and high > most):
        raise DataProblem(f"{name} can't be {low if least is not None and low < least else high}. It starts at {least}{'' if most is None else f' and ends at {most}'}.")
    return Range(low, expected, high)
