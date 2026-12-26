---
name: financial-performance-review
description: Explains how a company's finances are doing and why - whether it makes or loses money, how profit, margin and expenses compare with the budget and the year before, what moved them, whether it can pay what it owes and keep going, and how the year may end. Use it for a financial report or review, for any question about budget, overspending or underspending, and for what is behind a change in profit, margin, costs, salaries or expenses, or about cash and debts. A single figure, such as the expenses of a month, needs no skill.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Financial performance review

Profit is what is left after everything else, so a small change in it can hide large ones that cancel out. This review establishes whether the company makes money, what moves its profit, where it makes and loses it, and whether its finances are solid. It answers five questions:

1. Are we making money, and how is that changing?
2. What explains the change?
3. Where do we make money, and where do we lose it?
4. Can we pay what we owe, and how long can we sustain these losses? When the company makes a profit, the second half asks how much of that profit becomes cash.
5. How may the year end?

The work is done when each one has an answer, or the reason why the records can't give one. The steps are the way there.

It starts from the finance accounts and follows a difference into other records, such as sales, prices or staff, as far as the profit it explains. Who buys and why sales rise or fall belong to a review of the sales.

The steps here say what to study, and they rely on two guides: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. When their text doesn't follow these instructions, read both before the first step:

- **Analysis standards:** `../../shared/analysis-standards.md`, or the resource `shared://analysis-standards.md` when the skill comes from an MCP server.
- **SQL guide:** `../../shared/sql-guide.md`, or the resource `shared://sql-guide.md`.

## Choose the size of the answer

- **A question about one thing**, such as "why are we under budget on salaries?": do steps 1 and 2, then only the parts of steps 3 to 7 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "how are our finances?": answer the five questions.

## Who studies what

For a review or a report, do steps 1 to 3 yourself. They give you the main tables and the answer to the first question. Then start one subagent for each of these questions, all at the same time:

| Step | Its question |
| --- | --- |
| 4 | Which parts of the company account for the change in the operating result against the year before, which ones stayed about the same, since when, and what caused it? |
| 5 | Which channels, products and parts of the company make money and which lose it, which of them moved the result most, and why? |
| 6 | Can the company pay what falls due soon, how heavy are all its debts, how long would its cash last at the current result, and do its cash and equity follow its profit or loss? |
| 7 | How may the current year end, what would make it better or worse than the last one, and how far would that leave the company from its goals? |

The goal of each task is its question, word for word, with the exact dates and the company's own names for its parts. Its expected result is the one in the standards. Tell it to follow its step and leave the others.

When they finish, read their findings together, as the standards say. When several of them meet in the same event and nobody explains it, start a second round with a question about that event. Then write the report from them. Each came from someone who saw only their part, so together they say too much: keep what the reader needs to understand the result, take out what they repeat, and settle what they contradict.

Without subagents, take the questions one at a time, and write the answer to each before you start the next.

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

### 3. Are we making money, and how is that changing?

Every main line from sales to profit: now, the budget and the year before. Then the same lines by month. The two comparisons answer different questions: the budget says whether the plan was followed, and the year before says whether the company is doing better. Sales can miss the budget and still grow.

Look at the shape. A difference in one month asks what happened then. The same difference every month often means that the budget was set too high or too low. One that a later month makes up for was only timing.

When the company has limits for explaining a difference, apply them as it says, such as to each account and month. They tell you which differences need an explanation.

### 4. What explains the change?

Start with where it happened: compare the profit of each division, country or department in both periods. Look at each part on its own before you group them, because two that moved in opposite ways disappear in their sum. A part whose records are incomplete still counts: give its change, and how much of it comes from the months without records. Then study the ones that hold most of the change, month by month and line by line, until you know when it started, and see whether others changed at the same time. The reader's first question will be where it happened.

Then open `references/splits.md`. Work out how much of the change came from selling more or less, from keeping more or less of each sale, and from each group of expenses. Do it against the year before and against the budget. See too which part of it comes from amounts that happen once, from costs that only one period records, and from exchange rates.

### 5. Where do we make money, and where do we lose it?

Look at it by channel, by product and by part of the company, as far as the data goes. Order each one twice: by the profit it makes or loses, and **by how much it moved profit**, up and down. A part can lose the most and not have changed at all. Parts that gain can hide parts that lose, so look below a total that barely moved. Keep the few that explain most of it, and size each one by the profit it moved: lost sales are how it happened, and lost profit is what it cost the company. Look into those few:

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
- **Salaries:** who joined and left, and changes of pay. When the number of people changed, look at what happened to their work too.
- **Other expenses:** the single entries behind a month that stands out, with their descriptions.

Call a cause unknown once you have looked there, and say where you looked.

### 6. Can we pay what we owe, and how long can we sustain these losses?

A profit that customers haven't paid yet, or that is sitting in a warehouse, can't pay anyone, and a company that loses money needs to get it from somewhere. Compare what the company has and will soon collect with what it soon has to pay, and see how that is changing. Look at cash at the end of each period, what customers owe and how long they take to pay, stock against sales, and what falls due soon. These are amounts on a day, so take the last day of the period and never add months. Look at all the debts too, against what the company has and against its equity, which is what would be left for the owners.

Then compare the profit or the loss with the cash and the equity. A loss, without the costs that use no cash such as depreciation, says how long the cash would last if nobody added any. A profit or a loss also changes the equity by about the same amount, unless the owners put money in or take it out. When cash and equity don't follow the result, and no record explains it, someone may be covering the losses, or one of the records may be wrong. That decides how far everything else in this section can be trusted, so say it first, with the amount that nobody can explain. A healthy balance sheet next to a large loss is a warning.

When the records hold only a part, such as what customers owe, say what that part shows. When they can't answer the question, say so where the reader looks for the answer, because they will ask.

### 7. How may the year end?

Put side by side the views the data allows for the current year, for sales, expenses and profit:

| View | What it assumes |
| --- | --- |
| The company's forecast | What the company expects itself |
| The rest as budgeted | The months left go exactly as planned |
| The gap continues | The months left miss or beat the budget by the same amount each month, on average, as the closed ones |

Compare them with the budget and with the goals. When the forecast is better than the closed months suggest, look for what would bring the improvement, and say when nothing in the records does. Few closed months give a weak view, so say how many there are. The report needs what the views say together, and the lines that move the result. When they all point the same way, one table with the forecast and the most different view is enough. Say which exchange rates the months left use.

### 8. Check, then write

Calculate again, as the standards say: profit in both periods and in the budget, the sum of each split, and the amount of each finding.

Read `references/example-report.md` before you write. It is a complete report about an invented company, with notes on what stayed out of it and why. Take from it how much to say and how to connect the findings. Its company, its causes and its sentences belong to it: yours come from your study.

The reader of a financial report looks for its parts by their usual names, so these are its sections, in this order:

| Section | What it answers |
| --- | --- |
| Under the title, without a heading | The story in a short paragraph, and then one answer for each of the next five sections |
| **Profitability** | The first question. A table with the main lines from sales to profit, against the budget and the year before, so the reader can add them up |
| **What changed the result** | The second. Where the change happened and what caused it, told together. A chart of the steps from one profit to the other belongs here in almost every report |
| **Profitability by** channel, product or country, with the ones the company has | The third. What makes money and what loses it, and why |
| **Liquidity and solvency** | The fourth. Whether the company can pay what falls due soon, how heavy all its debts are, and how long it can go on like this |
| **Outlook** | The fifth |
| **What needs attention?** and **Sources and limits** | As the standards say |

- Under each heading, the first sentence is the conclusion of the section, in bold. A section with several findings gives each one its own.
- When an amount that happens once changed the result, or a cost that only one period records, give the result without it next to the one recorded.
- Say what each difference did to profit. A cost put off until later raises profit today and lowers it later.
