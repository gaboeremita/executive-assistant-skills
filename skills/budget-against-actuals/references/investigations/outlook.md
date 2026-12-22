# Investigating the full-year outlook

**Question to answer:** how the current fiscal year will end against its budget, how sure that is, and what would change it.

Open `references/method.md` first for how to run and read each method.

## Steps

1. Load the whole current fiscal year: actual results, budget and forecast. Set the `period` of the loading block to its closed months.
2. Run `outlook` for sales, gross margin, expenses and operating profit. It gives up to three views of the months left:

| View | What it assumes |
| --- | --- |
| Company forecast | What the company itself now expects, when it has a forecast |
| Rest on budget | The months left go exactly as planned |
| Gap continues | The months left miss or beat the budget like the closed ones did, on average |

3. Compare them. When the company forecast is far better than "Gap continues", the forecast expects a recovery. Look for what would cause it, and say when nothing in the data does.
4. Check whether the gap of the closed months is lasting, with `patterns`. "Gap continues" is a fair guess only for a lasting gap.
5. Check the season: how much of last year's sales came in the months that are left. With few years of history, say that the season is uncertain.
6. When the code says that exchange rates are unknown for the months left, run `rate_sensitivity` twice, with 5 percent and with 10 percent, and report how far the result moves.
7. When the last complete year showed a lasting difference, check whether this year's budget already took it into account.

## Bring back

- Each view for sales and operating profit, against the budget, with the last closed month.
- The view that the evidence supports best, and why.
- The two or three things that would change the result most, with their amounts.
- What is estimated and what is known, with the first month that uses the last known exchange rates.
- The `resultId` of the table with one row for each view of operating profit.
