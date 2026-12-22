# Investigating divisions

**Question to answer:** which parts of the company did better or worse than planned, what in each one caused it, and what the total hides.

Open `references/method.md` first for how to run and read each method.

## Steps

1. Compare sales, gross margin, expenses and operating profit with the budget by unit. Check that they add up to the totals in your task.
2. Run `offsets` on operating profit: how much the better ones gained, how much the worse ones lost, and the net.
3. For each unit that moved profit most, up or down, run `largest_impacts(by="unit")` and find the two or three accounts behind it.
4. Run `patterns` on operating profit by unit. A unit that misses every month needs a decision. One that missed once needs an explanation.
5. Compare each with the year before with `against_last_year`. It prints what each unit records now and had no results for then, so say how much of a change comes from that before calling it growth or decline. A unit can miss its budget and still be the one that grows most.
6. Run `analysis.limits()` and check what makes units hard to compare: ones without costs that the rest record, whose profit looks better than it is, ones that started during the period, sales between units, shared costs booked in one of them, and ownership of only a part. Read the company's documents before ranking departments by profit.

## Bring back

- Units ordered by what they did to profit, with their main reason and its amount.
- The gains and losses that cancel each other out.
- Units that are getting better or worse month after month.
- Each cause with its status, confirmed, likely or unknown, and the record that shows it.
- The `resultId` of a table with `unit` and the difference in operating profit, ordered from best to worst.
