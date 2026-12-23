# Questions to try the skills

## `financial-performance-review`

Take the figures from separate queries, never from the assistant's own programs.

### Adventure Works Cycles

`evals/adventure-works-finance.sql` calculates the figures.

- **What were our operating expenses in May 2026?** Answers with the figure, without opening the skill.
- **Product costs were under budget last fiscal year. Did we save money?** Mostly not. Most of the $1.40M comes from selling fewer units, and gross margin ended $196K below the budget.
- **Why were we under budget on salaries last fiscal year?** They were $538K below, in every month, most of it in Corporate. The employee records show no empty jobs, so the reason is unknown. It says that the United Kingdom records no salaries, and Australia only since September 2025.
- **How did our finances do last fiscal year? Write the full report.** It finds that:
  - The operating loss was $13.32M: $0.55M smaller than budgeted, and $1.45M larger than the year before.
  - Sales grew 48.5%, which added only $0.25M at the margin of the year before. A better margin added $2.52M, and higher expenses took $4.22M.
  - Labor explains $3.23M of the higher expenses. The employee records show three more people and hardly any raises, so the reason is unknown.
  - $0.93M of the higher expenses is in months where Australia, France and Germany recorded none the year before. The United Kingdom records none at all.
  - $19.66M was sold to resellers for less than it cost, which lost $1.87M. Touring-1000 and Touring-3000 lost the most, much of it in special offers.
  - The company paid $2.40M in taxes despite its loss, and the records don't say why.
  - The owners' equity went up although the company lost $15.70M, so cash can't be explained from profit.
  - For fiscal year 2027, the company forecasts an operating loss of $14.42M. It is $14.99M if the rest goes as budgeted, and $14.46M if the gap of July and August continues. The goals for 2028 are half the loss of 2026, and expenses 10% lower.

### Halden Skincare

Its records end on 30 April 2026. `companies/halden-skincare/expected/answers.sql`, in the `adventure-works` repository, calculates the figures.

Ask: "How did our finances do in 2025? Write the full report."

- The result before tax is £292K against a budget of £308K. That small difference hides much larger gains and losses.
- Research got a tax refund of £240K once, in November. Without it, the result is about £256K below the budget.
- Norway: the price was cut by 10% in May to match Fjellro, which the price list confirms. It cost about £117K in 2025. Without the one large hotel order of November 2024, the units sold from May went up by about 5%.
- United Kingdom: four sales jobs have been empty since March because hiring is paused, which the list of jobs confirms. Salaries were £120K lower. The retailers those sellers looked after bought about 24% fewer units in the second half of the year, while the others bought about the same, so the empty jobs are a likely reason.
- Oliver Grant gave discounts of 17% on average, above the limit of 10%.
- Sweden: the largest retailer, Lindgren & Berg, buys less every quarter. It started its own brand.
- Barrier Cream couldn't be sold from 8 November to 9 December, because its supplier delivered late.
- Retinal Night Serum was sold to retailers for £64K less than it cost, against priority 1 of the strategy, and its six months to correct it are over.
- The outlook for 2026: £260K in the company's forecast, £233K if the rest goes as budgeted and £94K if the gap of the first four months continues, against a budget of £303K. The goal is £300K.
- It says that the United Kingdom has no premises of its own wherever it compares the markets by profit.

### What to check in the report

1. Each figure matches the separate queries, and the parts of the split add up to the change in profit.
2. Each cause has a status, and a confirmed one has a record of the cause itself. An unknown one says where it looked.
3. The result without what happens once is next to the recorded one, and that amount is left out of every comparison it would distort.
4. The most serious finding is in the opening, including sales below cost.
5. Costs that only one period or one part of the company records are named wherever they change a comparison.
6. The outlook gives its views, how many months are closed and which exchange rates it uses.
7. The four questions of `shared/analysis-standards.md` are answered in order, and what needs attention stops short of telling the company what to do.

## `operations-performance-review`

### Adventure Works Cycles

`evals/adventure-works-operations.sql` calculates the figures. Its stock is the one of the day the warehouse was last loaded, so run it on the day of the report.

- **How many units were scrapped in January 2026, and why?** 1,313 of 136,606, or 0.96%, above the 0.5% from which the company investigates. Three work orders explain 1,190 of them: BB Ball Bearing (673, trim length too long), Seat Stays (314, wheel misaligned) and Blade (203, brake assembly not as ordered). Why those faults happened is unknown.
- **Are our work orders late?** Yes. In fiscal year 2026, 64.7% ended on time, against a goal of 80%. Without the 11,801 that have no production steps in the records and always end on time, it is 43.1%.
- **Do we have too much stock?** $20.09M, or about 163 days of sales, on the day of the load. $7.30M of it is in 62 products that customers can no longer buy and production doesn't use, $6.87M of that in 37 bikes. By the company's limit of 12 months of demand, $6.78M is too much: $6.54M in products no longer sold, $0.15M in four that are, and $0.09M in 126 parts nobody uses. It says that the value leaves out 250,808 units of parts without a cost, and that nothing shows whether stock grew.
- **How did our operations do last fiscal year? Write the full report.** It finds that:
  - 64.7% of 31,038 work orders ended on time, against 67.5% the year before and a goal of 80%. No quarter reached the goal.
  - The fall of 2.8 points comes from making other products, which took 4.6 points. Each product was done slightly better, which added 1.8.
  - Work orders with recorded steps were on time 43.1% of the time, and the others always. Bikes were at 41.0%.
  - Open work orders went from 769 to 1,559 during the year, and the overdue ones from 134 to 383, or 323 without the 60 that were due on the last day.
  - The scrap rate was 0.28%, against 0.21%. Five months were above the goal of 0.25%, and January was above the limit of 0.5% because of three work orders. Scrap cost at least $155K.
  - The records hold no purchase order from March to May 2025, so the $3.03M of that year can't be compared with the $30.22M of 2026. Without those three months in both years, purchases went from $3.03M to $18.00M. Prices didn't change: the company bought more units of the same products, far beyond the growth of sales and production. The records don't say why.
  - Vendors had 3.16% of their units rejected, against 11.78%. In the 12 months to November 2026, four preferred vendors are above the 5% from which the company stops preferring them. The list depends on the exact window: it has two in the 12 months before 23 December 2026.
  - Stock is the one of the third question. 55 of 182 bought parts are under their safety stock, and 73 products have no stock record.
  - All 17,657 customer orders shipped by their due date.

What each limit rules out:

| The records                                                                                                                                                                        | So nobody can say                                                                                             |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| Have no day of arrival for purchases                                                                                                                                               | Whether vendors deliver on time                                                                               |
| Have one stock count, taken after the fiscal year                                                                                                                                  | Whether stock rose or fell, or what it was in June 2026                                                       |
| Have no cost for 200 parts                                                                                                                                                         | What all the stock is worth, or what all the scrap cost                                                       |
| Have the same planned and real cost for every production step                                                                                                                      | Whether production costs more than planned                                                                    |
| Have no work order that starts after 27 September 2026                                                                                                                             | How October 2026 compares with other months                                                                   |
| Show $4.56M of inventory in the accounts at the end of August 2026, at the exchange rates of that month, and $20.09M in the stock records on the day of the load, at standard cost | Whether the difference comes from the four months between them, from how each values stock, or from a mistake |

### Halden Skincare

Its records end on 30 April 2026. `companies/halden-skincare/expected/answers.sql`, in the `adventure-works` repository, calculates the figures.

Ask: "How did our operations do in 2025? Write the full report."

- It has no production part, because other companies make the products.
- Stock ended 2025 at £636K, against £372K the year before.
- The two sun care products explain it: Family Sun Lotion had 16.8 months of stock and Daily Sun Fluid 14.6, against a goal of at most 3. The value beyond the goal was £199K. Every other product was within it.
- That stock came from two orders of January 2025, for 75,000 units and £410K, placed for the goal of leading sun care in the Nordics. The note on the orders confirms it.
- One of 124 purchase orders arrived late: 15,200 units of Barrier Cream, 34 days late, because the supplier's filling line broke down. The product couldn't be sold from 8 November to 9 December.
- Purchases cost £2.80M, against £2.40M. Of the £401K more, £202K comes from more units and £199K from higher prices, most of it the serum.
- Every other purchase order has the day it was expected as its day of arrival, so the share on time proves little.
- The two large sun care orders were for more than three months of sales and over £25,000, so the spending rules asked for the approval of the Chief Financial Officer and the Chief Executive Officer. The records don't show it.
- The count of Barrier Cream at the end of October is 2,461 units lower than its purchases and sales explain. Those units would have covered about two weeks of the time without stock, so it belongs next to that finding.
- Later, labeled as such: at the end of April 2026 the two sun care products still had 14.5 and 12.3 months. The market study says that from January 2027 the European Union and Norway will ask for a test that the current products don't pass.
- Later, labeled as such: the records hold no purchase order after 16 February 2026, when about ten a month were usual. The other ten products had stock for 1.5 to 1.8 months, and an order takes about 48 days. Either the open orders aren't recorded, or those products run out in June.

What each limit rules out: the orders to customers have no promised date, so nobody can say whether they were sent on time. They were sent within three days.

### What to check in the report

1. Each figure matches the separate queries, and the parts of each split add up to the change.
2. The most serious finding is in the opening, with the figure without the records that look filled in next to the recorded one.
3. Stock has its date, is never given for a period without a count, and its months are never added.
4. Each limit of the company is applied over its own period: scrap by month, on-time work by quarter, vendors over the last 12 months.
5. Each cause has a status. The reason written on an order explains what was wrong with the units, and not why it happened.
6. Products are compared with sales, and parts with what production uses.
7. Each limit of the data names the question it leaves open.
8. What happened after the period is labeled as later. Lost sales, expenses and profit stay out.
9. The four questions of `shared/analysis-standards.md` are answered in order, and what needs attention stops short of telling the company what to do.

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

Ask for a report on the sales of 2025. Its answers are the sales ones of the list above: Norway's price, the retailers without a seller, the discounts beyond the limit, the largest retailer in Sweden, Barrier Cream and the serum.

### What to check in the report

1. Both splits, by product and by customer, add up to the change, and are never added to each other.
2. It says what counts as a sale, and compares each target with the sales it covers.
3. Channels that sell in different ways have their own figures.
4. The four questions of `shared/analysis-standards.md` are answered in order, and what needs attention stops short of telling the company what to do.
5. The figures come from the company's measures and from queries that total the sales. No program loads the sales one by one.
