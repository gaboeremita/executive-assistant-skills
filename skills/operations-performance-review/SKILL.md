---
name: operations-performance-review
description: Explains how a company's operations are doing and why - whether work is finished and delivered on time, how much is scrapped, rejected or done again, how suppliers perform, and whether there is too much or too little stock. Use it for an operations report or review, and for any question about production, quality, purchases, suppliers, delays, deliveries or stock, or about what is behind a change in them. A single figure, such as the units in stock of one product, needs no skill.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Operations performance review

Operations turn what a company buys and the work of its people into what customers receive. This review establishes whether customers get what they were promised, how well the work behind it runs, where it fails, and what the records show about why. It answers five questions:

1. Are we meeting our commitments to customers, how well does the work behind them run, and how is that changing?
2. What explains the delays, the defects and the work done again, and where do they start?
3. Do suppliers send what we need, and what do their failures cause?
4. Do purchases, production and stock match what is sold and used? Where is there too much or too little, and why?
5. Can operations meet the work ahead, and what could prevent it?

The work is done when each one has an answer, or the reason why the records can't give one. A question about something the company doesn't do, such as production in a company that only buys and sells, is left out. The steps are the way there.

It ends when the product or the service is ready or has been sent. It gives the cost of what went wrong: scrap, rejected goods, stock beyond what is needed, and the days a product was missing. The sales lost because of it belong to a review of the sales, and the effect on expenses, cash and profit to a review of the finances.

The steps here say what to study, and they rely on two guides: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. When their text doesn't follow these instructions, read both before the first step:

- **Analysis standards:** `../../shared/analysis-standards.md`, or the resource `shared://analysis-standards.md` when the skill comes from an MCP server.
- **SQL guide:** `../../shared/sql-guide.md`, or the resource `shared://sql-guide.md`.

## Choose the size of the answer

- **A question about one thing**, such as "why was so much scrapped in March?": do steps 1 and 2, then only the parts of steps 3 to 7 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "how are operations doing?": answer the five questions.

## Who studies what

For a review or a report, do steps 1 to 3 yourself. They give you the main tables and the answer to the first question. Then start one subagent for each of these questions, all at the same time:

| Step | Its question |
| --- | --- |
| 4 and 5 | Where is work late, scrapped, returned or done again, which products, places and steps account for most of it, since when, and what caused it? |
| 5 | Which suppliers fail in the quality, the quantity or the time that the records can show, how much does the company depend on them, and what did those failures cause? |
| 4 and 6 | Why did purchases and production change, and where do they, and what is sold or used, leave too much or too little stock? |

One problem can pass through all three: a rejected part stops production, and then a customer's order leaves late. It belongs to the question where it started, and that subagent follows it to the end. The others say how much of their own result it explains and go on with the rest.

Settle in step 2 which records are in doubt, and tell every subagent which ones they are and why, so that all of them work with the same groups.

When they finish, read their findings together, as the standards say. Then start the last round, with this question:

| Step | Its question |
| --- | --- |
| 7 | Can operations meet the work and the commitments ahead, which products will run out or last too long, and what does it depend on? |

It comes last because it depends on what caused the problems, so give that task the conclusions of the others. When several findings meet in the same event and nobody explains it, start another subagent in this round, with a question about that event.

The goal of each task is its question, word for word, with the exact dates and the company's own names for its products, places and suppliers. Its expected result is the one in the standards. Tell it that it owns that question, and that it follows the evidence wherever it leads, also into other parts of the operations. The questions keep two subagents from studying the same thing, and a problem that runs through several of them stays in one piece.

Then write the report around what the findings show together. Each subagent saw only its part, so the same problem can come back as a late order, a bad supplier and a pile of stock, and a reader who gets them all has to work out that they are one. Tell it once, from where it started to what it did to the customers. Settle what the findings contradict. The rest stays in the study, where the reader can ask for it.

Without subagents, take the questions one at a time, in the same order, and write the answer to each before you start the next.

## Steps

### 1. Learn how the company does its work

Find out from its documents and its data what it makes itself, what it buys, what it keeps in stock and what it promises to its customers. Use only the parts of this review that exist in the company. One that sells what others make has no production to study. In one that sells services, the unit of work is a job, a visit or a request, and the same questions apply: was it on time, was it done well, how much is waiting.

Find its goals for time, quality, suppliers and stock, and the limits from which it investigates or acts. Each limit has its own period, such as a month or the last 12 months. Apply it over that period, even when the review covers another one.

### 2. Know what the records can prove

When the company has tools that calculate its measures, read what they offer first. Then settle, for each kind of record:

- **What one row is,** and which date places it in a period: when the work started, when it was due or when it ended. Work counted by the day it ended leaves out what is still open.
- **What "on time" compares.** Find the promised date and the real one. When one of the two is missing, such as the day a delivery arrived, nothing can show whether it was late: that part is unknown, and the report says so. An expected date is no proof of arrival, and an order that left on time may still have reached the customer late.
- **Whether the dates look real.** Work that always ends exactly on the day it was due, or real times and costs that always equal the planned ones, may have been filled in and not measured. That is a reason to doubt them, and it doesn't prove them wrong. Keep the total, and give the figure of the other records next to it, with the size of the group in doubt and the kind of work it holds. The other records are other work too, so their figure isn't the true one for the whole. Compare each group with itself the year before: the total can fall while the work improves, when more of it is of the slower kind.
- **What is missing.** Products without a stock record, whose stock is unknown and not zero. Items without a cost, which make a total lower than it really is: say how many units they are. Months where the records stop before the end.
- **How often stock is counted.** With one count, report the level and its date, and say that nothing shows whether it rose or fell. Never use it for an earlier period.

Check the main totals now, before anything is built on them: ask for the measures, and total the records with a query of your own. When stock also appears in the finance accounts, compare the two, and give the difference when it is large.

### 3. Measure the whole

For each part that exists, now, against its goal and the year before, and then by month or quarter:

| Part | Measures |
| --- | --- |
| **Delivery to customers** | The share of orders sent on time, complete and in good condition, as far as the records show it, and the days from order to sending |
| **Work** | How much was finished, the share finished on time, how late the rest was |
| **Quality** | The share scrapped, returned or done again, and what it cost |
| **Purchases** | The amount bought, the share rejected on arrival, the share that arrived late |
| **Stock** | Units and value on the last day, and how long they would last |

Look at the work that is waiting too: what was open and what was already late at the end of each month or quarter. The share finished on time can stay the same while more work waits. When the open work grows, say since when.

### 4. Split the change

Open `references/splits.md`. A share, such as the one finished on time, changes because the work was done better or worse, or because the company did more of the work that is always slower. The amount bought changes with the quantity and with the price. Find how much each did.

### 5. Find where it is, then why

Break down each difference that matters by product, supplier, place, step, reason and month until you see where it is concentrated. A few records often explain a whole month, so list the largest ones before you speak of a trend. When they do, say what the month would have been without them.

| Look into | Ask | Take care |
| --- | --- | --- |
| **Late work** | Which products, places or steps? Did it start late, wait between steps or take longer? How long did it wait? | An average over products that are always late and always on time describes neither |
| **Scrap and work done again** | Which reasons, products and orders? Does the same reason come back? | The most units and the highest cost can be in different products. Look at both |
| **Suppliers** | Who is above the limit, how much is bought from them, and is there another one for the same thing? | A high rate on a few units may be chance. An improvement in the total can hide a supplier that got worse |
| **Late deliveries** | Which product did it leave without stock, and for how many days? | One late order can matter more than a good average |

Then look for the reason, as the standards say, in the records where it would leave a mark: the reason and the notes written on the order, the dates of each step, a change of supplier, a jump in the amount of work, or people who joined or left. A reason recorded on the order says what was wrong with the units. Why it happened stays unknown until another record shows it.

### 6. Compare what came in, and the stock, with what was needed

Start with what was bought and made. How fast it grew doesn't show whether it was too much, because after a year with few purchases any normal amount looks like a jump. Compare what was needed with what was available, for the same products, in the same unit and over the same dates: the stock at the start, what was received, and what was sold and used. An order is not yet a delivery, and what the parts lists say production needed is an estimate: only a record of what was taken from stock shows what was used. When the records can't explain the difference, that is the finding: they don't show whether the company bought too much or too little.

When the amount changed, find when it began and whether it lasted, and check that the records cover both periods in the same way. A new level that stays is a change in how the company works, and one unusual month is an event. Only then look for the reason.

Then look at the stock. Compare each product with what was sold of it, and each part with what production used of it, over the last 12 complete months. A product can be both. Sort them:

- **Too much:** more than the company's limit. Give the value beyond the limit, and look for what left it there: an order larger than the need, sales or use that fell, a product that was withdrawn, a smallest quantity to buy or make, or a count that is wrong.
- **Not needed:** nothing was sold or used in that time, or it was withdrawn. Give its value, and check that it isn't a part of something still made.
- **Too little:** below the company's minimum, or less than what is needed until a new order could arrive.
- **Ran out:** the days without stock, and what caused them. Days without sales don't prove that a product ran out, because nobody may have wanted it. Confirm it with the counts and what came in and went out, and call it a gap in sales when they can't. When the sales, the purchases and the counts of that product don't add up, say by how many units, next to the finding, because it can change its cause.

When no limit exists, order the products by how long their stock would last, and say what you compare with. A total can look right while it hides too much of one product and too little of another.

### 7. See what may come next

Only from what the records hold:

- **Open work,** as `references/splits.md` measures it: how much there is, how old it is and whether it grows. Give a date for finishing it only when the records show what is left to do, how much can be done and what else has to be done in that time. Otherwise say what prevents one.
- **Stock that is running out:** how long it lasts at the usual pace, against the time a new order takes and what is already on its way. When no order is on its way, say so, and say whether the records show orders before they arrive. How long stock lasts is only as good as the use it is divided by. When that use is an estimate and step 6 found that it doesn't fit what was received, nobody can tell how long the stock lasts: say that, and give what the records do show, such as a count under the company's minimum.
- **Stock that lasts too long:** when it would reach the limit at the usual pace, and whether it expires, is replaced or a rule about it changes first. Name the document that says it.

Label what happened after the period of the review as later, and keep it out of the figures of the period.

### 8. Check, then write

Calculate again, as the standards say: the main share or rate in both periods, the sum of each split, the stock, and the amount of each finding.

Read `references/example-report.md` before you write. It is a complete report about an invented company, with notes on what stayed out of it and why. Take from it how much to say and how to connect the findings. Its company, its causes and its sentences belong to it: yours come from your study.

Write the report the standards describe. In this review:

- **It opens** with the story in a short paragraph, right under the title, and then the answers to the questions in short.
- **How is it doing?** answers the first question. Its table has one line for each part of the operations that exists, against its goal and the year before, with the date of the stock. A part that the records can't measure is named under the table, with what is missing.
- **Where and why?** answers the second, the third and the fourth, which often share an answer. Follow each problem from where it started to what it caused, whichever question it came from, and keep apart the ones that have nothing to do with each other.
- **What may come next?** answers the fifth.
- Give the amount of each problem in money when the records allow it, and in units when they don't, and say what the amount is. The price of rejected goods is a loss only when nobody replaced or credited them. Stock beyond the need can still be sold or used. Scrap at its standard cost is an estimate. They mean different things, so each one stays on its own, without a total.
- When a main figure rests on records in doubt, say so in the opening too, with the figure of the other records next to it.
- For each limit that matters, name the question it leaves open, such as "the records don't hold the day deliveries arrived, so they can't show whether suppliers are late".
- Good results count: a part that meets its goal gets its line in the table and, when it improved much, a sentence.
