# Investigating people and expenses

**Question to answer:** which expenses left the budget, whether that is a saving, a delay or a cost still to come, and how much is due to the number of people and how much to pay.

Open `references/method.md` first for how to run and read each method.

## Steps

1. Compare total expenses and each group under them with the budget, then the accounts inside the groups that moved most. Check the total against the one in your task.
2. Run `beyond_threshold` with the company's limits, and `patterns` on the largest lines, in total and by unit.
3. Compare the largest expenses with sales. Commissions, freight and similar costs follow sales, so say how much of their difference sales alone would explain.
4. For people:
   - Split salaries with `split_by_quantity`, by unit and using headcount, when the company budgets it. The sum of the units is the company's figure. `from_quantity` is fewer or more people, `from_rate` is a different average pay.
   - Check headcount against the employee records: how many people worked each month, who joined and who left. When the two disagree, say so and trust the source the company's documents prefer.
   - Check pay against the pay records: the rates in force and when they changed. An average pay that moved without a change in rates means a different mix of jobs, hours or units.
   - Look for units whose salaries start, stop or jump during the period, and for units that record none.
5. For each large saving, look for the other side: work that wasn't done, repairs or marketing put off, jobs left empty. A cost put off comes back.

## Bring back

- The expense lines that explain most of the difference, each with its amount and whether it lasts.
- Salaries in their two parts, with what the employee and pay records confirm or contradict.
- For each line: a saving, a delay, or unknown.
- Each cause with its status, confirmed, likely or unknown, and the record that shows it.
- Questions that only a manager can answer.
- The `resultId` of the table of expense lines against the budget.
