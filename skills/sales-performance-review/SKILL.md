---
name: sales-performance-review
description: Explains how a company's sales are doing and why - whether they grow or fall, against the targets and the year before, and which products, prices, discounts, customers, sellers and channels explain it, and whether the trend can last. Use it for a sales report or review, for what is behind a rise or a fall in sales, and for questions about lost customers, discounts or how sellers and channels are doing. A single figure, such as the sales of a month, needs no skill.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Sales performance review

Sales are a result. They can grow while prices fall, customers leave and a few buyers carry everything. This review establishes how well the company sells, where the growth or the decline comes from, how good those sales are, and what needs attention. It answers four questions:

1. How much are we selling, and how is that changing?
2. What explains the change?
3. Which sellers, products and customers are behind it?
4. Can the current trends last?

The work is done when each one has an answer, or the reason why the records can't give one. The steps are the way there.

It follows each sale as far as what it leaves after the cost of what was sold, and ends there. Expenses, operating profit, cash and the finance accounts belong to a review of the finances, also when the company's goals mention them. A sales budget is a target like any other, also when it is kept in the finance accounts. When it measures sales in another way, compare it with the sales figure measured that same way, and say in one sentence how the two differ.

The steps here say what to study, and they rely on two guides: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. When their text doesn't follow these instructions, read both before the first step:

- **Analysis standards:** `../../shared/analysis-standards.md`, or the resource `shared://analysis-standards.md` when the skill comes from an MCP server.
- **SQL guide:** `../../shared/sql-guide.md`, or the resource `shared://sql-guide.md`.

## Choose the size of the answer

- **A question about one thing**, such as "why did we sell less in the north?": do steps 1 and 2, then only the parts of steps 3 to 6 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "how are sales doing?": answer the four questions.

## Who studies what

For a review or a report, do steps 1 to 3 yourself. They give you the main tables and the answer to the first question. Then start one subagent for each of these questions, all at the same time:

| Step | Its question |
| --- | --- |
| 4 and 5 | What explains the change in sales against the year before: which products, channels, customers and sellers account for most of it, since when, and what caused it? |
| 5 | Which sales leave the most and the least after the cost of what was sold, how much do discounts and sales below cost take, and why? |
| 4, only with a target | Where did sales miss or beat the target, since when, and why? |

The first one does both splits, because what was sold and who bought it are two views of the same change, and the cause often shows only when they are read together.

When they finish, read their findings together, as the standards say. Then start the last round, with this question:

| Step | Its question |
| --- | --- |
| 6 | Which part of the current result can be expected to continue, which part is at risk, and what does it depend on? |

It comes last because it depends on what caused the change, so give that task the conclusions of the others. When several findings meet in the same event and nobody explains it, start another subagent in this round, with a question about that event.

The goal of each task is its question, word for word, with the exact dates and the company's own names for its products, channels and places. Its expected result is the one in the standards. Tell it to follow its step and leave the others.

Then write the report around what the findings show together. Each subagent saw only its part, so several of them explain the same change in their own way, and a reader who gets them all has to work out how they fit. Settle what they contradict, and choose the explanation that best tells what happened. Bring in the others where they add something to it, such as who bought the new products or what those sales left after their cost. The rest stays in the study, where the reader can ask for it.

Without subagents, take the questions one at a time, in the same order, and write the answer to each before you start the next.

## Steps

### 1. Learn how the company sells

Find out from its documents and its data what it sells, to whom, through whom, and how often a customer usually comes back. A shop that sells to thousands of people once, a firm that wins ten projects a year and a service people renew every month need different measures. Choose the few that show whether this company sells well, and leave the others out.

Find its targets for sales, whoever they belong to: the company, a team, a seller, a product. Find its rules on prices and discounts too.

### 2. Know what a sale is in the records

When the company has tools that calculate its measures, read what they offer first. Their definitions settle most of these points:

- **What the amount means.** An order, an invoice, income in the accounts and money received are four different figures. Choose the one the company calls sales, name it in the report, and use it everywhere.
- **What a row is.** When a row is one line of an order, amounts of the whole order repeat or are missing, and orders are counted by their number.
- **What to leave out or subtract:** cancelled orders, returns, tax, shipping, and sales between parts of the same company.
- **Which sales a target covers,** so that it is compared with the same ones.

Check the total sales of both periods now, before anything is built on them: ask for the measure, and add up the records with a query of your own.

The next steps work from small tables of totals, one for each question, such as sales by month and channel. Take each from the company's measures, or from a query when they leave it out. Ask for the period and the same one a year before, with the same columns, and for several tables in one program. Read single sales only for the few that explain a cause.

### 3. How much are we selling, and how is that changing?

Sales by month against the target and the year before, with the number of orders, units, customers who bought, and the average order. Take the target of both periods too, because a target that rose faster than sales explains part of the distance from it. Take enough earlier months to see the usual shape of a year. Look at the shape: a sudden change, a slow one, one bad month, or the same everywhere. When channels sell in different ways, such as shops and the web, measure each one on its own as well, because their sum can hide both. When something that happens once changed the result, give the result without it too.

### 4. What explains the change?

Open `references/splits.md`. Work out how much of the change in sales came from:

- how much was sold, at what price and with what discount, and which things were sold;
- customers who arrived, left, or stayed and bought more or less.

Each split explains the whole change. Tell the one that explains it best, and take from the other only what changes the story.

When there is a target, explain the distance from it as well, as far as its detail allows. What moved sales since last year may say nothing about why they missed the plan.

### 5. Which sellers, products and customers are behind it?

Find the products, customers, sellers, channels or places that explain the change. Compare both periods, ordered **by how much each one adds to the change**, up and down: the largest is often not the one that moved. These tables show you where to look; the report names the few that matter and says why. Compare each of those few with others like it over the same months: a fall they all share has another cause than a fall of its own. Look into those few:

| Look into | Ask | Take care |
| --- | --- | --- |
| **Products** | Which grow, which fade, which are new? Does the company depend on a few? | A product launched or withdrawn during a period has fewer months to sell |
| **Prices and discounts** | Did list prices change, or what customers really pay? Who gives the discounts, on what, and within the rules? Did more units pay for them? | A lower average price can come from selling more of the cheap things |
| **Sales below cost** | When the records hold costs, is anything sold for less than it costs, and how much is lost? | Use the cost of that date |
| **Customers** | Who left, who buys less and since when? How much do the largest bring? | A large customer is large in sales; whether they leave a profit is another question |
| **Sellers and channels** | How is each one doing against their own target and their own last year? | A territory, its customers and the months worked explain much of a seller's result, so compare people only when those are alike |

Then look for the reason, as the standards say. A sale needs an offer, something to deliver, a customer who wants it and someone or something that brings them. Look at what changed in each around the date the difference starts. The reason can be outside sales, in what the company makes, buys or pays for: follow it as far as the sales it explains.

### 6. Can the current trends last?

Look at what the result depends on, from what was already found:

- customers who stay and buy more, or new ones who make up for those who leave;
- the same products selling more, or new ones with their first sales;
- what customers are willing to pay, or discounts and sales below cost;
- many buyers, or a few of them and orders that happen once.

See whether it went on. When the records hold months after the period, compare them with the same months a year before, and say that they come after it. Look too at what is already certain, such as signed orders, renewals or a price that changes next month. Say which part of the result can be expected to continue, which part is at risk, and what the records can't tell.

Keep what is agreed apart from what is estimated, and take the usual shape of the year into account. With less than two full years, describe the trend and leave out the number.

### 7. Check, then write

Calculate again, as the standards say: the total sales of both periods, the target, the amount of each finding, and the sums of both splits.

Read `references/example-report.md` before you write. It is a complete report about an invented company, with notes on what stayed out of it and why. Take from it how much to say and how to connect the findings. Its company, its causes and its sentences belong to it: yours come from your study.

Write the report the standards describe. In this review:

- **It opens** with the story in a short paragraph, right under the title, and then the answers to the four questions in short.
- **How is it doing?** answers the first question. Its table has sales against the target and the year before, and the few measures you chose in step 1. A chart of sales by month against the target or the year before belongs in almost every report.
- **Where and why?** answers the second and the third, which usually share an answer: what happened, and the products, customers or sellers it happened through. Tell them together, and keep findings apart when they have nothing to do with each other. Start with the explanation of the change, such as "customers bought 6% more units and paid 4% less for each". The table of a split goes in only when it explains the change better than a sentence.
- **What may come next?** answers the fourth.
