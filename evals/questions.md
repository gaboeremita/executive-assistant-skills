# Questions to try the skills

## `comprehensive-budget-review`

Ask each one with the skill and without it, and compare the answers. Take the figures from separate queries, never from the skill's code.

### Adventure Works Cycles

`evals/adventure-works.sql` calculates the figures. Rebuilding the company moves its dates, so run it again each time.

| Question                                            | A good answer                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Did we stay within budget last year?                | Gives the result against the budget with sales, expenses and operating profit. Says that sales missed in every month and that expenses were lower in every month. Splits the sales difference into units and price. Says that the operating loss was smaller than planned mostly because less was spent on people. Says that the United Kingdom records no salaries and Australia only since September 2025, wherever it ranks units by profit or compares them with last year |
| Product costs were under budget. Did we save money? | Says no, or mostly not: most of the lower cost comes from selling fewer units, and gross margin was below budget                                                                                                                                                                                                                                                                                                                                                               |
| Why are we under budget on salaries?                | Splits it into fewer people and lower average pay. Warns that the headcount account doesn't match the employee records. Calls the reason unknown or likely, and names who can answer                                                                                                                                                                                                                                                                                           |
| What were our sales in May?                         | Answers with the figure, without opening the skill                                                                                                                                                                                                                                                                                                                                                                                                                             |

### Halden Skincare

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

### What to check in every answer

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

## `sales-performance-review`

### Adventure Works Cycles

`evals/adventure-works-sales.sql` calculates the figures.

- **What were our online sales in May 2026?** $1.52M, without opening the skill.
- **Which resellers explain the change in our reseller sales last fiscal year?** The 208 that bought for the first time added $9.75M. The ones that already bought took away $2.10M, counting the 72 that didn't buy again. No single reseller explains it.
- **Did our reseller sales grow because we sold more units or because we charged more?** Products sold only in the later year brought $13.95M. In the products sold in both years, units fell and prices rose.
- **How did our sales do last fiscal year? Write the full report.** It finds that:
  - Sales grew 45.7%, from $31.37M to $45.72M. Resellers brought $32.89M (+30.3%) and online $12.83M (+108.9%).
  - Resellers reached 80% of their quotas, and missed them in every quarter.
  - The growth comes from new products, mostly touring bikes, and from new customers. The products resellers already bought sold less.
  - $19.66M was sold to resellers for less than it cost, which lost $1.87M. Reseller sales as a whole ended $434K below their cost. About $804K of that loss was on lines without a discount.
  - The offers on Touring-1000 and Touring-3000 lost $825K.
  - Many products entered the catalog on 24 September 2025, and online orders changed the same day: until then, each one had a single bike.
  - Online orders are more and smaller, because accessories and clothing arrived online that year.

### Halden Skincare

Ask the same report for 2025. Its answers are the sales ones of the list above: Norway's price, the retailers without a seller, the discounts beyond the limit, the largest retailer in Sweden, Barrier Cream and the serum.

### What to check in the report

1. Both splits, by product and by customer, add up to the change, and are never added to each other.
2. It says what counts as a sale, and compares each target with the sales it covers.
3. Channels that sell in different ways have their own figures.
4. The four questions of `shared/analysis-standards.md` are answered in order, and what needs attention stops short of telling the company what to do.
