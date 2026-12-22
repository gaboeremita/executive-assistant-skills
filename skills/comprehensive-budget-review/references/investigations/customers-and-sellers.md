# Investigating who bought and through whom

**Question to answer:** which customers bought less or more, on what terms, who or what brought the sale, and how much of the difference in sales that explains.

A sale can come through a salesperson, a branch, a partner, a website or a campaign, and "seller" here means any of those. Another subagent studies what was sold, its prices and whether it could be delivered. This work uses the sales records and needs no other guide.

**Two decimals at most.** Round what people read, and calculate with the exact figures: £64K or £6.24M for large amounts, £24.51 for the price or cost of one unit, 17.1% for a percentage. Only exchange rates keep more.

## Steps

1. Read the description of the data and list what this company records about its customers, its sellers, the terms it gives, such as discounts, credits, free months or longer payment, and the dates when any of them changed.
2. Load the sales records of the period and of the same months a year before into one table: a row for each month, division, channel, customer and seller, with units, sales before and after discounts. Many small customers can share one row. Ask for every row, and keep every column the next steps need. In the same program, load the records from step 1.
3. Check that the sales of the table agree with the total in your task.
4. **Find where the difference is.** Split it into customers who arrived, customers who left, and customers who stayed and bought more or less. Then order customers, groups of customers and sellers by how much each one adds to it, up and down, and keep the few that explain most of it. One very large sale can hide or invent a trend, so look at the result without it too.
5. **Ask what changed around those few,** and test it on the records, one or two in each program:

| What can change | The question | It can look like |
| --- | --- | --- |
| Who attends them | Did the person, branch, partner or campaign behind them stop, start or change? | Someone who left, a closed branch, a campaign that ended |
| The terms | Did they get different discounts, credits or payment terms? Are any beyond the company's own limits, and who gave them? | Discounts that grew at one seller, credits after complaints |
| How they buy | Less often, less each time, or fewer of them? | Cancelled renewals, smaller orders, a slow decline over quarters |
| Their own business | Did something happen on their side? | A customer who makes it themselves, a merger, a project that finished |

6. For each cause that holds, compare the customers it touched with the ones it didn't touch over the same months. When both moved the same way, the cause is something else. Its amount is the part that only the touched ones show.

Follow the difference instead of a list. Each kind of company has its own reasons, and the ones of this company are in its own records.

## Bring back

You are done when the few customers and sellers from step 4 have a cause with its amount, or a plain "the records don't show why" with what you tested. Name every person and customer that a test points to.

- Each cause with its amount, its status, confirmed, likely or unknown, the record that shows it, and the other explanations you checked.
- What was given beyond the company's own limits, by whom, and how much, even when it explains little of the difference.
- Whether it lasts, with the first month it appears.
- The `resultId` of the table of customers that changed most, and of the terms by seller.
