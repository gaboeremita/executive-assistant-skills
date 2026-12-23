---
name: financial-performance-review
description: Explains how a company's finances are doing and why - whether it makes or loses money, how profit, margin and expenses compare with the budget and the year before, what moved them, and how the year may end. Use it for a financial report or review, for any question about budget, overspending or underspending, and for what is behind a change in profit, margin, costs, salaries or expenses. A single figure, such as the expenses of a month, needs no skill.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Financial performance review

Profit is what is left after everything else, so a small change in it can hide large ones that cancel out. This review finds what moved profit, how much each thing did, and what the records show about why.

It starts from the finance accounts and follows a difference into other records, such as sales, prices or staff, as far as the profit it explains. Who buys and why sales rise or fall belong to a review of the sales.

Two guides follow these instructions: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. The steps here say what to study.

## Choose the size of the answer

- **A question about one thing**, such as "why are we under budget on salaries?": do steps 1 and 2, then only the parts of steps 3 to 7 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "did we stay within budget last year?": do every step.

## Steps

### 1. Learn how the company makes money

Find out from its documents and its data what brings money in, what it spends most on, and which costs grow with sales and which stay the same. Find its financial goals, its budget and forecast and how each is made, and the limits from which it explains a difference.

Look for its own warnings about the accounts, such as an account nobody trusts or a department that pays for others. They decide what each figure can prove.

### 2. Know what the accounts hold

When the company has tools that calculate its measures, read what they offer first. Then settle:

- **Which profit.** Gross, operating and net profit are different figures. Choose the ones the company's goals use, and call them by its names.
- **The last closed month.** Accounts often close later than sales are recorded. Compare closed months only.
- **Which kind of figure.** Actual, budget and forecast amounts are compared, and never added together.
- **What is missing.** Look at sales and expenses by part of the company and month, in both periods. A part that records no salaries looks more profitable than it is. One that began to record them this year looks worse than last year.
- **What counts twice.** Sales between parts of the same company, and a total next to the accounts inside it.

Check the main totals now, before anything is built on them: ask for the measures, and add up the accounts with a query of your own. Compare the sales of the accounts with the sales records too, and learn why they differ.

### 3. Measure the whole

Every main line from sales to profit: now, the budget and the year before. Then the same lines by month. The two comparisons answer different questions: the budget says whether the plan was followed, and the year before says whether the company is doing better. Sales can miss the budget and still grow.

Look at the shape. A difference in one month asks what happened then. The same difference every month often means that the budget was set too high or too low. One that a later month makes up for was only timing.

When the company has limits for explaining a difference, apply them as it says, such as to each account and month, and count how many pass.

### 4. Split the change in profit

Open `references/splits.md`. Work out how much of the change came from selling more or less, from keeping more or less of each sale, and from each group of expenses. Do it against the year before and against the budget. Then see which part of it comes from amounts that happen once, from costs that only one period records, and from exchange rates.

### 5. Find what is behind it

Order the parts **by how much each one moved profit**, up and down, and do the same for the divisions, countries or departments of the company. Parts that gain can hide parts that lose, so give both when they cancel out. Keep the few that explain most of it, and look into those:

| Look into | Ask | Take care |
| --- | --- | --- |
| **Margin** | Did prices, discounts, the cost of each unit or the mix of things sold change it? Is anything sold for less than it costs, and how much is lost? | Selling less also lowers the cost. It is a saving only when each unit costs less |
| **People** | Is it the number of people or what they are paid? Who joined, who left, which jobs are empty? | Compare the accounts with the staff records. When they disagree, say so |
| **Other expenses** | Is it a saving, a cost put off until later, or a cost still to come? | Some follow sales, such as commissions and freight. Only what goes beyond the change in sales is a difference of their own |
| **Parts of the company** | Which one moved the total, and through which line? | Shared costs and missing ones make some look better than others |
| **Interest, taxes and other income** | Did they change what was left after running the business? | They say little about how it is run |

A loss counts even when the budget planned for it. The budget holds what was expected, which can be a poor result.

Then look for the reason, as the standards say, in the records where it would leave a mark:

- **Sales that fell short:** late deliveries, days without stock, a change of price, a customer who left.
- **A lower margin:** price lists, special offers, who gave the discounts, and the cost of each product over time.
- **Salaries:** who joined and left, and changes of pay. When a job stays empty, look at the work it did too, such as the orders of the customers that person looked after.
- **Other expenses:** the single entries behind a month that stands out, with their descriptions.

Call a cause unknown once you have looked there, and say where you looked.

### 6. Look at cash, debts and stock

Do this when the records hold them: a profit that customers haven't paid yet, or that is sitting in a warehouse, can't pay anyone. Look at cash at the end of each period, what customers owe and how long they take to pay, stock against sales, and what falls due soon. These are amounts on a day, so take the last day of the period and never add months.

First compare the change in what the owners have, the equity, with the profit of the same period. When it doesn't follow and no record explains it, such as new capital or a dividend, report the amounts without explaining cash from profit, and say why.

When the records hold nothing about cash or debts, say it in the limits.

### 7. See how the year may end

Put side by side the views the data allows for the current year, for sales, expenses and profit:

| View | What it assumes |
| --- | --- |
| The company's forecast | What the company expects itself |
| The rest as budgeted | The months left go exactly as planned |
| The gap continues | The months left miss or beat the budget by the same amount each month, on average, as the closed ones |

Compare them with the budget and with the goals. When the forecast is better than the closed months suggest, look for what would bring the improvement, and say when nothing in the records does. Few closed months give a weak view, so say how many there are. Say which exchange rates the months left use.

### 8. Check, then write

Calculate again, as the standards say: profit in both periods and in the budget, the sum of each split, and the amount of each finding.

Write the report the standards describe. In this review:

- The first table has the main lines from sales to profit, against the budget and the year before, so the reader can add them up.
- Right after it, say in one sentence what moved profit, such as "a better margin added £2.5M and higher expenses took £4.2M".
- When an amount that happens once changed the result, give the result without it next to the one recorded.
- Cash, debts, stock and missing records get a finding when a goal depends on them or they change how the result should be read. Otherwise they are one sentence in the limits.
- Say what each difference did to profit in plain words. Lower salaries because jobs are empty raise profit today, and may lower sales later.
- A chart of the steps from one profit to the other belongs in almost every report. Choose the others by what you found.
