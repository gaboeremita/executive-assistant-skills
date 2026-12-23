---
name: operations-performance-review
description: Explains how a company's operations are doing and why - whether work is finished and delivered on time, how much is scrapped, rejected or done again, how suppliers perform, and whether there is too much or too little stock. Use it for an operations report or review, and for any question about production, quality, purchases, suppliers, delays, deliveries or stock, or about what is behind a change in them. A single figure, such as the units in stock of one product, needs no skill.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Operations performance review

Operations turn what a company buys and the work of its people into what customers receive. This review finds whether that work is done on time, well and with the right amount of stock, where it fails, and what the records show about why.

It ends when the product or the service is ready or has been sent. It gives the cost of what went wrong: scrap, rejected goods, stock beyond what is needed, and the days a product was missing. The sales lost because of it belong to a review of the sales, and the effect on expenses, cash and profit to a review of the finances.

Two guides follow these instructions: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. The steps here say what to study.

## Choose the size of the answer

- **A question about one thing**, such as "why was so much scrapped in March?": do steps 1 and 2, then only the parts of steps 3 to 7 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "how is production doing?": do every step.

## Steps

### 1. Learn how the company does its work

Find out from its documents and its data what it makes itself, what it buys, what it keeps in stock and what it promises to its customers. Use only the parts of this review that exist in the company. One that sells what others make has no production to study. In one that sells services, the unit of work is a job, a visit or a request, and the same questions apply: was it on time, was it done well, how much is waiting.

Find its goals for time, quality, suppliers and stock, and the limits from which it investigates or acts. Each limit has its own period, such as a month or the last 12 months. Apply it over that period, even when the review covers another one.

### 2. Know what the records can prove

When the company has tools that calculate its measures, read what they offer first. Then settle, for each kind of record:

- **What one row is,** and which date places it in a period: when the work started, when it was due or when it ended. Work counted by the day it ended leaves out what is still open.
- **What "on time" compares.** Find the promised date and the real one. When one of the two is missing, such as the day a delivery arrived, nothing can show whether it was late. An expected date is no proof of arrival.
- **Whether the dates look real.** Work that always ends exactly on the day it was due, or real times and costs that always equal the planned ones, may have been filled in and not measured. When a group of records looks like that, give the figure with and without it, and say how large it is.
- **What is missing.** Products without a stock record, whose stock is unknown and not zero. Items without a cost, which make a total lower than it really is: say how many units they are. Months where the records stop before the end.
- **How often stock is counted.** With one count, report the level and its date, and say that nothing shows whether it rose or fell. Never use it for an earlier period.

Check the main totals now, before anything is built on them: ask for the measures, and total the records with a query of your own. When stock also appears in the finance accounts, compare the two, and give the difference when it is large.

### 3. Measure the whole

For each part that exists, now, against its goal and the year before, and then by month or quarter:

| Part | Measures |
| --- | --- |
| **Work** | How much was finished, the share finished on time, how late the rest was |
| **Quality** | The share scrapped, returned or done again, and what it cost |
| **Purchases** | The amount bought, the share rejected on arrival, the share that arrived late |
| **Stock** | Units and value on the last day, and how long they would last |
| **Delivery to customers** | The share sent on time, and the days from order to sending |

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
| **Amount bought** | Did it follow what was sold or used in production? | When purchases grow much faster than both, say so, and look for the reason in stock, prices and new products |
| **Late deliveries** | Which product did it leave without stock, and for how many days? | One late order can matter more than a good average |

Then look for the reason, as the standards say, in the records where it would leave a mark: the reason and the notes written on the order, the dates of each step, a change of supplier, a jump in the amount of work, or people who joined or left. A reason recorded on the order says what was wrong with the units. Why it happened stays unknown until another record shows it.

### 6. Compare stock with what needs it

Compare each product with what was sold of it, and each part with what production used of it, over the last 12 complete months. A product can be both. Sort them:

- **Too much:** more than the company's limit. Give the value beyond the limit, and look for the purchase or the production order that brought it.
- **Not needed:** nothing was sold or used in that time, or it was withdrawn. Give its value, and check that it isn't a part of something still made.
- **Too little:** below the company's minimum, or less than what is needed until a new order could arrive.
- **Ran out:** the days without stock, and what caused them. Days without sales don't prove that a product ran out, because nobody may have wanted it. Confirm it with the counts and what came in and went out, and call it a gap in sales when they can't. When the sales, the purchases and the counts of that product don't add up, say by how many units, next to the finding, because it can change its cause.

When no limit exists, order the products by how long their stock would last, and say what you compare with. A total can look right while it hides too much of one product and too little of another.

### 7. See what may come next

Only from what the records hold:

- **Open work** and how long it would take to finish at the usual pace.
- **Stock that is running out:** how long it lasts at the usual pace, against the time a new order takes and what is already on its way. When no order is on its way, say so, and say whether the records show orders before they arrive.
- **Stock that lasts too long:** when it would reach the limit at the usual pace, and whether it expires, is replaced or a rule about it changes first. Name the document that says it.

Label what happened after the period of the review as later, and keep it out of the figures of the period.

### 8. Check, then write

Calculate again, as the standards say: the main share or rate in both periods, the sum of each split, the stock, and the amount of each finding.

Write the report the standards describe. In this review:

- The first table has one line for each part of the operations that exists, against its goal and the year before, with the date of the stock.
- Give the cost of each problem in money when the records allow it, and the units when they don't. Never add the value of stock to the cost of scrap: stock can still be sold or used.
- When a figure rests on records that look filled in, put the figure without them next to it, in the opening too.
- For each limit that matters, name the question it leaves open, such as "the records don't hold the day deliveries arrived, so they can't show whether suppliers are late".
- Good results count: a part that meets its goal gets its line in the table and, when it improved much, a sentence.
