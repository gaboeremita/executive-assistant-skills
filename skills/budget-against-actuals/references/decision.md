# Working out a decision

**Question to answer:** which option should the company choose, what has to be true for it to work, and what would change the choice.

You work on one decision, whose finding is already proven. The code compares the options. You find them, find evidence for what each assumes, and judge. This guide has everything you need to use the code, so open no other file of the skill.

## 1. Start from what the company already decided

Search its documents for the goals, the priorities, the limits on what it does, the rules for choosing between options and who approves. Search each of these on its own, and also the subject of the decision.

- **It already decided the matter:** the decision left is how to carry it out and by when, such as which products get which measure. Name the document and its deadline.
- **It has its own questions for choosing:** answer every one of them.
- **An option breaks one of its limits:** keep it in the table, and say which limit rules it out.

When a goal, a rule or an approver isn't in the documents, say so. Write it as a question for the user.

## 2. List the options

Take three to five that a manager could really choose:

- **Change nothing** is always the first. It has a cost too: the loss of another year.
- The smallest change that solves the problem.
- One that reaches the company's goal, such as its target margin, when covering the cost falls short of it.
- A mix, when the cases differ. A product that almost covers its cost and one far below it need different measures, and so do two customers or two teams.

Each one is a different action. The same price rise at 10% and at 12% is one option with a range.

## 3. Find what each option assumes

The table has examples. For any other assumption, such as how many customers a campaign brings, how much of a cost a stricter rule recovers or what a new employee achieves, look for the last time something similar happened in the company.

| Assumption | Where to look |
| --- | --- |
| How many units a new price loses | Past price changes of the same or similar products, and the units sold after each one |
| How much of the cost disappears without the product (`avoidable`) | What the cost is made of: materials and purchased parts disappear, while rent, machines and permanent staff mostly stay |
| How far the cost can fall | Its history, the prices of other vendors, scrap and rework |
| What the same customers also buy (`linked_margin`) | The margin of everything else sold to the customers of these products |
| What the change costs, once and each year | Quotes, past projects, and the company's documents |

Give each assumption its source, and one of these names:

- **Measured:** a record shows it.
- **Estimated:** you worked it out from something similar. Say from what.
- **Assumed:** nothing shows it. Use a wide range, as (low, expected, high), and name who could give the real figure.

People expect costs too low, results too good and changes too fast. When a value is estimated or assumed, place the expected one toward the cautious end of the range. Only a measured value goes in as a single number. A cost cut nobody has achieved yet is assumed, and its range starts near zero change. The expected value is the most reasonable one, never an extreme: the extremes are the ends of the range.

Settle every range from its evidence before you see any result, and keep it after. When a result looks wrong, look for evidence that was missed. A range that changes until an option wins proves nothing. When another reasonable range would change the choice, the honest answer is that nobody knows yet, and the decision is the test that finds out.

## 4. Compare them

Choose this skill when you run the program. An option is made of one or more parts, of two kinds:

- **`Move`**, when it changes the price, the cost or the units of what the company sells. `Decision` then needs the groups sold today.
- **`Effect`**, for anything else: jobs, discounts and other rules, campaigns, suppliers, systems, projects. It takes how much of something changes and the profit that each one leaves.

```python
from decision_analysis import Decision, Move

# Twelve months of each product, model or channel, in one currency.
groups = query_function(sql='SELECT ... AS "group", SUM(...) AS sales, SUM(...) AS cost ... GROUP BY 1')

decision = Decision(groups, avoidable=(60, 80, 100), linked_margin=50000)
print(decision.needed(margin=0).to_string(index=False))   # to cover the cost
print(decision.needed(margin=10).to_string(index=False))  # to reach the company's goal

options = {
    "Raise the price 10%": Move(price=10, units=(-30, -15, 0), linked=(-30, -15, 0)),
    "Lower the cost 8%": Move(cost=(-10, -8, -3), units=0, one_off=40000),
    "Stop selling it": Move(units=-100, linked=(-100, -50, 0)),
    "Raise A, stop B": [
        Move(groups=("A",), price=10, units=(-30, -15, 0), linked=(-15, -8, 0)),
        Move(groups=("B",), units=-100),
    ],
}
print(decision.tipping_points(options, choice="Raise the price 10%").to_string(index=False))
result = decision.compare(options)
```

A decision that touches no price, cost or units needs no groups:

```python
from decision_analysis import Decision, Effect

options = {
    "Hire two people": [
        Effect("sales won", quantity=(0, 90000, 200000), profit_each=0.4, yearly_cost=60000, one_off=5000),
        Effect("overtime saved", quantity=(2000, 5000, 8000)),
    ],
    "Ask for approval above the limit": [
        Effect("discounts no longer given", quantity=(10000, 25000, 50000)),
        Effect("sales lost", quantity=(-80000, -30000, 0), profit_each=0.4),
    ],
}
result = Decision().compare(options)
```

`query_function` is the function of the tool that runs SQL, which returns a table. The numbers above only show the form. Every number in yours comes from step 3. `price`, `cost`, `units` and `linked` are percentages of change, and `units` is always given, even when it is 0. `linked` is a share of the whole `linked_margin`, so an option with several moves gives it once, on its first move. "Change nothing" is always in the result.

`profit_change` is the new sales, minus the new cost, minus today's margin, plus the change in linked margin, minus the yearly cost. When fewer units are sold, only the avoidable part of their cost disappears. Check that the sales, the cost and the margin of the groups match the finding in your task.

Check the first and the last sale of each group too. When a product was sold for only part of the twelve months, a full year is larger than its figures: say how many months they cover, next to every amount for a year.

| Result | What it says |
| --- | --- |
| `price_change_needed`, `cost_change_needed` | How far the price has to rise, or the cost to fall, for each group to reach that margin |
| `stopping_pays_from_avoidable` | Stopping a product sold below cost raises profit only when more than this share of its cost really disappears. Below it, every sale still helps to pay for the rest |
| `profit_change` | What the option adds to one full year of profit, once it works completely |
| `worst`, `best` | The extremes when every range turns out badly, or well, at the same time |
| `assumptions` | Everything the option assumes, as low / expected / high. It stays with the table, for the appendix of the report |
| `margin`, `margin_percent` | The gross margin of these products after the change, at their full cost, to compare with the company's goals |
| `payback_months` | How long the yearly gain takes to cover the one-off cost |
| `tipping_point` | The value from which another option would be better, when only that assumption changes |
| `inside_range` | True means the choice depends on that assumption, because its range includes the tipping point |

Compare the option you prefer with the second best too, with `against="..."`.

## 5. Choose

The reader needs one recommendation. When the evidence is thin, recommend the option that holds up best across the ranges, give it low confidence, and make its first step the test that settles the doubt.

The highest `profit_change` is where the choice starts. Weigh with it:

- Whether it serves the company's first priority, and reaches its goal.
- How bad its worst case is, and whether the company could live with it.
- How easily it can be undone. A price can go back, and a customer who left may not return.
- What the code leaves out: customers, staff, suppliers, quality and the time of the people who do it.

Then make the strongest case for the option you rejected. When its case holds, change your choice or lower how sure you are.

- **High confidence:** the choice stays the same across every range.
- **Medium:** one assumption could change it, and you name it.
- **Low:** several could, or the main one is assumed. Recommend the test that settles it.

## 6. Plan it in stages

- The first step: small, soon and possible to undo, such as one region, one model or one customer group.
- What to measure, and the figure that says continue, change or stop. Always give it as a number, such as "stop if this region sells more than 25% fewer units after two months". Take it from the tipping point, on its safe side. Without a tipping point inside the possible values, use the worst value of the range.
- Who decides and who carries it out, by role, with dates. Keep the notice periods and deadlines of the company's documents.

## Bring back

**Two decimals at most.** Round what people read, and calculate with the exact figures: £64K or £6.24M for large amounts, £24.51 for the price or cost of one unit, 17.1% for a percentage. Only exchange rates keep more.

1. The decision in one sentence, its confidence, and the number at which to stop or change course. Then what the company had already decided about it, with the document.
2. The table of options with `profit_change`, `worst`, `best` and `margin_percent`, and what has to be true for each. Give the `resultId` of `compare`.
3. The choice, its confidence, and why each other option lost.
4. The assumptions of each option, copied from the `assumptions` column, each one measured, estimated or assumed, with its source.
5. The result of `tipping_points` for your choice, against changing nothing and against the second best: how many units, how much price or how much avoidable cost it can lose before the other one wins.
6. The effect on other sales, in money.
7. The first step, the number that says continue or stop, who decides, and the dates.
8. What is still unknown, and who can answer it.
