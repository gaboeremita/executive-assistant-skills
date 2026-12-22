# Investigating product cost and margin

**Question to answer:** did the company keep more or less of each sale than planned, and did a lower cost come from saving money or from selling less.

Open `references/method.md` first for how to run and read each method.

## Steps

1. Compare sales, the cost of products and gross margin with the budget, in total and by unit.
2. Work out the margin as a percentage of sales, actual and budgeted. A lower cost with a lower percentage is no saving.
3. Split the cost line with `split_by_quantity`, by unit. The sum of the units is the company's figure. `from_quantity` is cost avoided because fewer units were sold. `from_rate` is a different cost for each unit, which is the only part that can be a saving.
4. Set that beside the same split of sales. A cheaper mix lowers both the price and the cost of the average unit, so compare the two `from_rate` figures before calling one of them good.
5. Look for the record behind a different unit cost, in whatever this company spends to deliver what it sells: the cost history of products, purchase prices, scrap and freight, or the hours of its people, subcontractors and hosting. Check how the company measures cost. When it uses standard costs, actual purchase prices may appear in another account.
6. Look at returns, discounts and other lines between sales and margin.
7. Load the sales records of both years into one table, and work out from it the margin of each group of things sold in each channel against the year before. List everything sold for less than it cost, even when the budget expected it.

## Bring back

- The difference in margin, in money and in percentage points.
- The cost difference in its two parts, with a plain answer to "did we save money?".
- The units where the margin moved most.
- What was sold for less than it cost: the groups, their sales and their loss, this year and the year before.
- Each cause with its status, confirmed, likely or unknown, and the record that shows it.
- The `resultId` of the table of margin by unit.
