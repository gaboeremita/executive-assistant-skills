# Investigating what was sold

**Question to answer:** how much of the difference in sales came from selling more or less, how much from price and mix, where, and what the records show about why.

What the company sells can be products, subscriptions, projects, hours, rooms or anything else, and "unit" here means one of those. Another subagent studies who bought and through whom. Open `references/method.md` first for how to run and read each method.

## Steps

1. With the loading block, write one program for the whole picture of the budget: each sales line against the budget and the year before, by division and by month, the split of quantity against price and mix by division with `split_by_quantity`, and whether it lasts. That split is the figure for every answer: one worked out by product gives other amounts, so use product figures only to show where the difference is. An account that counts the units of several lines splits only the line that holds them all. Check the totals against your task.
2. Read the description of the data and list what this company records about what it sells: its catalogue, its prices, what it needs to deliver, and the dates when any of them changed.
3. Load the sales records of the period and of the same months a year before into one table: a row for each month, division, channel and thing sold, with units, list price, sales and cost. Ask for every row, and keep every column the next steps need. In the same program, load the records from step 2.
4. **Find where the difference is.** Order the things sold, the channels and the months by how much each one adds to it, and keep the few that explain most of it, up and down. Look at the shape too: a sudden change, a slow one, a gap of some weeks, or the same shortfall everywhere.
5. **Ask what a sale needs there,** and test each part on the records, one or two in each program:

| What a sale needs | The question | It can look like |
| --- | --- | --- |
| An offer | Did the price, the terms or the catalogue change just before? | A new price list, a plan that closed, a product launched late |
| Something to deliver | Could the company deliver what was asked for? | Empty stock, a team fully booked, a system down, rooms under repair |
| Demand | Did people want less of it, or something else? | A season, a competitor, a new law, a cheaper version of the same thing |
| The usual mix | Did the shares of cheap and expensive things move? | More basic plans, fewer large projects |

6. For each cause that holds, compare what it touched with what it didn't touch over the same months. When both moved the same way, the cause is something else. Its amount is the part that only the touched ones show.

Follow the difference instead of a list. Each kind of company has its own reasons, and the ones of this company are in its own records.

## Bring back

You are done when the few places from step 4 have a cause with its amount, or a plain "the records don't show why" with what you tested. Name everything that a test points to, and say how many of the things sold a cause reached.

- The difference in sales, with its two parts, by division and added up.
- Each cause with its amount, its status, confirmed, likely or unknown, the record that shows it, and the other explanations you checked.
- Whether it lasts, with the number of months on each side.
- The `resultId` of the table of sales by month, with `actual` and `budget`, and of the split by division.
