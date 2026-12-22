# Running and reading the comparison

Every method belongs to the `analysis` of the loading block and returns a table. `lines` takes names or numbers of accounts, one or a list. `by` takes the columns to split by, such as `"unit"` or `["unit", "month"]`.

| To find out | Call |
| --- | --- |
| What the data lacks | `analysis.limits()` |
| Each line against its budget | `analysis.compare(lines, by=...)` |
| The same lines against the year before | `analysis.against_last_year(lines, by=...)` |
| Which months and accounts must be explained | `analysis.beyond_threshold(percent, amount, by=...)` |
| Whether good and bad results cancelled out | `analysis.offsets(lines, by="unit")` |
| Which accounts moved profit most | `analysis.largest_impacts(by=...)` |
| How much came from quantity, how much from price or pay | `analysis.split_by_quantity(line, quantity, by="unit")` |
| The steps from budgeted to actual profit | `analysis.profit_bridge(sales, product_cost, expenses, units=..., to=...)` |
| Lines month by month | `analysis.by_month(lines)` |
| Whether a difference lasts | `analysis.patterns(lines, by=...)` |
| How the year will end | `analysis.outlook(lines, year=(first, last))` |
| What exchange rates could change | `analysis.rate_sensitivity(lines, year=(first, last), percent=5)` |

A program returns one table in `result`. Print the others, short, with `print(table.to_string(index=False))`. A table you want to draw has to be the `result` of a program: `result = table` is enough, since your tables stay ready. Long tables are cut to what matters with `.head(...)` or a filter.

Ask for everything you can already name in one program, with a title above each table. The first one, where `main_lines` has every line on the way from sales to profit, including taxes, so that they add up to it:

```python
# the loading block, then:
print(analysis.limits().to_string(index=False))
print(analysis.against_last_year(main_lines).to_string(index=False))
print(analysis.largest_impacts().head(12).to_string(index=False))
result = analysis.compare(main_lines)
```

## Reading the results

**Two decimals at most.** Round what people read, and calculate with the exact figures: £64K or £6.24M for large amounts, £24.51 for the price or cost of one unit, 17.1% for a percentage. Only exchange rates keep more.

**Percentages.** The code measures them against the size of the budget, so a smaller loss than planned reads as an improvement. A percentage of a very small budget says little: give the amount.

**Favorable and unfavorable.** They follow each account's effect on profit. Sales below budget are unfavorable, costs below budget are favorable.

**The company's limits.** `beyond_threshold` applies both limits to each month and account. A total can look calm while many months pass the limits, so report how many did and what they share. It counts only the accounts that make up profit, so say that next to the number.

**Differences that cancel out.** A small total can hide a large gain and a large loss. When `offsets` shows both, report both.

**Quantity against rate.** `from_quantity` is what selling or hiring more or fewer did, at the budgeted price or pay. `from_rate` is what a different price or pay for each one did. The rate is an average, so it also moves when the mix changes: more cheap products sold, or more junior people hired. Call it "price and product mix" or "pay and mix of jobs", and look for the price list or the pay records before naming either. `not_split` holds groups without a quantity to compare.

**Lasting or not.**

| Pattern | What it means | What to say about the future |
| --- | --- | --- |
| lasting | Most months are on the same side | It will probably go on unless something changes |
| one month | One month explains most of it | Find out what happened that month |
| reversed | Later months made up for it | It was timing, with little effect on the year |
| mixed | No clear shape | Say so, without a trend |

A difference on the same side every month by a similar percentage suggests that the budget itself was set too high or too low. Compare the year before with its own budget too, with a second `BudgetAnalysis` for that period: the same shape two years in a row makes it likely.

**Compared with last year.** Sales below budget can still be growth. Give both comparisons, because together they tell whether the company did badly or planned too much.

**Quantity and price.** Split by unit and add up the units: that is the figure for the company in every answer. A split of the company as one gives other amounts, because it also counts a move between units with different averages, such as fewer jobs in the unit that pays least. Both add up to the same difference, so two splits that disagree are two methods, and the one by unit goes in the answer. The "Units sold" step of `profit_bridge` is what the units did to profit, after the cost of the products, so it is smaller than what they did to sales.

**Costs that are missing.** `limits` names the units without accounts that the rest use, and `against_last_year` prints how much of each unit's profit has no counterpart in the year before. A unit without salaries looks more profitable than it is, and one that started recording them this year looks worse than last year. Say this next to every sentence that ranks units by profit or compares their profit with last year. The comparison with the budget holds when the budget lacks the same accounts.

## Traps

- A line and the lines inside it say the same thing. Report the total or its parts, and never add both.
- Fewer units sold also lowers the cost of products. Compare the margin before calling lower cost a saving.
- Costs that follow sales, such as commissions and freight, should fall when sales fall. Only what fell beyond that is a saving.
- Results that start or stop during the period, such as a new country, change every average.
- An account that the company's documents warn about can support "likely" at most.
- The budget holds what was planned, not what was right.
