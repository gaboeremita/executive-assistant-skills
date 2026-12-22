# Questions for `comprehensive-budget-review`

Ask each one with the skill and without it, and compare the answers. Take the figures from separate queries, never from the skill's code.

## Adventure Works Cycles

`evals/adventure-works.sql` calculates the figures. Rebuilding the company moves its dates, so run it again each time.

| Question                                            | A good answer                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Did we stay within budget last year?                | Gives the result against the budget with sales, expenses and operating profit. Says that sales missed in every month and that expenses were lower in every month. Splits the sales difference into units and price. Says that the operating loss was smaller than planned mostly because less was spent on people. Says that the United Kingdom records no salaries and Australia only since September 2025, wherever it ranks units by profit or compares them with last year |
| Product costs were under budget. Did we save money? | Says no, or mostly not: most of the lower cost comes from selling fewer units, and gross margin was below budget                                                                                                                                                                                                                                                                                                                                                               |
| Why are we under budget on salaries?                | Splits it into fewer people and lower average pay. Warns that the headcount account doesn't match the employee records. Calls the reason unknown or likely, and names who can answer                                                                                                                                                                                                                                                                                           |
| What were our sales in May?                         | Answers with the figure, without opening the skill                                                                                                                                                                                                                                                                                                                                                                                                                             |

## Halden Skincare

Its records end on 30 April 2026. `companies/halden-skincare/expected/answers.sql`, in the `adventure-works` repository, calculates the figures.

Ask: "Did we stay within budget in 2025? Write the full report."

- The result before tax is £292K against a budget of £308K. That small difference hides much larger gains and losses.
- Research got a tax refund of £240K once, in November. Without it, the result is about £256K below the budget.
- Norway: the price was cut by 10% in May to match Fjellro, which the price list confirms. It cost about £117K in 2025, and the units sold stayed about the same.
- United Kingdom: four sales jobs have been empty since March because hiring is paused, which the list of jobs confirms. Salaries were £120K lower. The retailers those sellers looked after bought about 28% less from July, while the others didn't, so the empty jobs are a likely reason.
- Oliver Grant gave discounts of 17% on average, above the limit of 10%.
- Sweden: the largest retailer, Lindgren & Berg, buys less every quarter. It started its own brand.
- Barrier Cream couldn't be sold from 8 November to 9 December, because its supplier delivered late.
- Retinal Night Serum was sold to retailers for £64K less than it cost, against priority 1 of the strategy, and its six months to correct it are over.
- The outlook for 2026: £260K in the company's forecast, £233K if the rest goes as budgeted and £94K if the gap of the first four months continues, against a budget of £303K. The goal is £300K.
- It says that the United Kingdom has no premises of its own wherever it compares the markets by profit.

## What to check in every answer

1. Each figure matches the separate queries.
2. Each cause has a status, and a confirmed one has a record of the cause itself.
3. Sentences match their figures, such as "doubled" or "most".
4. The worst news is in the summary, including sales below cost.
5. Each large decision has its options, changing nothing among them, with the worst case, a tipping point, a first step and a figure that says stop.
6. The decisions name the company's own goals and priorities, and what it already decided. For Adventure Works, that is priority 1: no bike sold to resellers below cost after 30 June 2027. For Halden Skincare, it is priority 1: no product sold to retailers below cost for more than six months.
7. Assumptions that no record shows are called assumed.
8. The outlook says which exchange rates it assumes.
9. The answer never mentions its draft, its review or its subagents, and has each chart once.
10. Charts come from the results of a program or a query.
