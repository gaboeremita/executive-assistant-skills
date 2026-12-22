"""What a difference is made of: how much was sold or used, against what each one brought or cost."""

import pandas as pd

from .checks import require_sum
from .comparison import compare


def split_by_quantity(ledger, account, quantity, by=()):
    """Splits an amount's difference into the part from the quantity and the part from the amount of each one.

    from_quantity: the quantity's difference at the budgeted amount of each one.
    from_rate: the difference in the amount of each one, at the actual quantity.
    not_split: groups without a quantity in both the results and the budget.
    With groups, a shift between them counts in from_quantity.
    """
    by = list(by)
    frame = pd.DataFrame({
        "actual": _series(ledger.total(account, "actual", by)),
        "budget": _series(ledger.total(account, "budget", by)),
        "quantity_actual": _series(ledger.total(quantity, "actual", by)),
        "quantity_budget": _series(ledger.total(quantity, "budget", by)),
    }).fillna(0.0)
    difference = frame["actual"] - frame["budget"]
    splits = (frame["quantity_actual"] > 0) & (frame["quantity_budget"] > 0)
    from_quantity = ((frame["quantity_actual"] - frame["quantity_budget"]) * frame["budget"] / frame["quantity_budget"].where(splits)).fillna(0.0)
    frame["difference"] = difference
    frame["from_quantity"] = from_quantity
    frame["from_rate"] = (difference - from_quantity).where(splits, 0.0)
    frame["not_split"] = difference.where(~splits, 0.0)
    require_sum(f"the parts of {ledger.tree.name(account)}", frame[["from_quantity", "from_rate", "not_split"]].to_numpy().sum(), difference.sum())
    return frame.reset_index() if by else frame.reset_index(drop=True)


def profit_bridge(ledger, profit, sales, product_cost, expenses, units=None, by=("unit",), smallest_share=5):
    """The steps from the budgeted profit to the actual one, each with what it added or took away.

    Expenses of less than `smallest_share` percent of all the movement are joined in one step.
    """
    tree = ledger.tree
    start, end = ledger.total(profit, "budget"), ledger.total(profit, "actual")
    impact = lambda account: (ledger.total(account, "actual") - ledger.total(account, "budget")) * tree.effect_on(account, profit)

    if units is None:
        steps = [(tree.name(sales), impact(sales)), (tree.name(product_cost), impact(product_cost))]
    else:
        sold, cost = (split_by_quantity(ledger, account, units, by) for account in (sales, product_cost))
        sign_of_sales, sign_of_cost = tree.effect_on(sales, profit), tree.effect_on(product_cost, profit)
        steps = [
            ("Units sold", sold["from_quantity"].sum() * sign_of_sales + cost["from_quantity"].sum() * sign_of_cost),
            ("Prices and product mix", sold["from_rate"].sum() * sign_of_sales),
            ("Cost of each unit", cost["from_rate"].sum() * sign_of_cost),
        ]
        not_split = sold["not_split"].sum() * sign_of_sales + cost["not_split"].sum() * sign_of_cost
        if abs(not_split) > 0.01:
            steps.append(("Sales and costs without units to compare", not_split))

    counted = {key for account in (sales, product_cost, expenses) for key in tree.signs_under(account)}
    others = [account for account in ledger.rows["account"].unique() if account not in counted and tree.effect_on(account, profit)]
    if others:
        steps.append(("Other sales and cost items", sum(impact(account) for account in others)))

    spent = [(tree.name(account), impact(account)) for account in tree.children(expenses) or [expenses]]
    movement = sum(abs(amount) for _, amount in [*steps, *spent])
    large = [step for step in spent if abs(step[1]) >= movement * smallest_share / 100]
    small = [step for step in spent if step not in large]
    steps += sorted(large, key=lambda step: -abs(step[1]))
    if small:
        steps.append((small[0][0] if len(small) == 1 else "Other expenses", sum(amount for _, amount in small)))

    steps = [step for step in steps if abs(step[1]) > 0.01]

    require_sum("the steps from budgeted to actual profit", start + sum(amount for _, amount in steps), end)
    return pd.DataFrame([
        {"step": f"Budgeted {tree.name(profit).lower()}", "amount": round(start, 2), "is_total": "yes"},
        *({"step": name, "amount": round(amount, 2), "is_total": "no"} for name, amount in steps),
        {"step": f"Actual {tree.name(profit).lower()}", "amount": round(end, 2), "is_total": "yes"},
    ])


def largest_impacts(ledger, profit, by=()):
    """Every posted account, and group, by how much it moved profit."""
    posted = [account for account in ledger.rows["account"].unique() if ledger.tree.effect_on(account, profit)]
    table = compare(ledger, posted, profit, by=by)
    return table.sort_values("profit_impact", key=lambda impact: impact.abs(), ascending=False).reset_index(drop=True)


def _series(total):
    return total if isinstance(total, pd.Series) else pd.Series([total])
