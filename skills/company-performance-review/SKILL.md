---
name: company-performance-review
description: Explains how a whole company is doing and why - whether it is getting closer to its goals and priorities, what connects the results of its sales, finances, operations and people, which results help one part and harm another, and where it is heading. Use it for a report or review of the whole company, for a report for the CEO or the board, and for questions about the company's goals, priorities or strategy, or about how one area affects the others. A question about a single area, such as only the sales or only the stock, belongs to the review of that area.
metadata:
  long-task: 'true'
  shared: analysis-standards.md sql-guide.md
---

# Company performance review

Each area of a company sees its own results. Sales can celebrate a record year that Finance pays for and Production can't keep up with, and each of them is right about its own part. This review shows how the whole company is doing, whether it is moving toward its goals and priorities, and what connects its results across areas, including important problems that no goal covers. It answers four questions:

1. How is the company doing, and is it getting closer to its goals and priorities?
2. What explains its position, and how do the different parts of the business affect each other?
3. Which results help the whole company, and which come at a cost or a risk to another part of it?
4. Where is the company heading, can it reach its goals in time, and what does that depend on?

The work is done when each one has an answer, or the reason why the records can't give one. The steps are the way there.

The reader is the CEO, who answers for the whole company. Where the standards speak of the reader's area, read the company. The CEO hears about each area from the person who runs it, and nobody else tells them how the areas fit together. So say what each finding means for the company as a whole, and which priorities it helps or holds back.

The report has to make sense to someone who has read no other one, so it holds the evidence behind each of its conclusions. The breakdowns that only matter inside one area belong to the review of that area.

The steps here say what to study, and they rely on two guides: the analysis standards say how to get the figures right, prove a cause and write the report, and the SQL guide how to write queries. When their text doesn't follow these instructions, read both before the first step:

- **Analysis standards:** `../../shared/analysis-standards.md`, or the resource `shared://analysis-standards.md` when the skill comes from an MCP server.
- **SQL guide:** `../../shared/sql-guide.md`, or the resource `shared://sql-guide.md`.

## Choose the size of the answer

- **A question about one thing**, such as "are we going to reach our goal for online sales?": do steps 1 and 2, then only the parts of steps 3 to 6 that answer it. Write a few paragraphs, with a chart when it helps.
- **A review or a report**, or an open question such as "how is the company doing?": answer the four questions.

## Who studies what

For a review or a report, do steps 1 to 3 yourself. They give you the main tables, the answer to the first question, and the list of what needs explaining.

Then start one subagent for each thing on that list, all at the same time. Its question has this form, with what happened written in the words of the company:

> Why did [what happened], and what did it do to the rest of the company?

For example: "Why did the delivery business double its sales while it lost more money, and what did it do to the rest of the company?" The first half finds the cause. The second follows it into the other areas, which is what this review is for.

The goal of each task is its question, with the exact dates and the company's own names. Its expected result is the one in the standards. Tell it that it owns that question, and that it follows the evidence into any area. Tell all of them which records are in doubt and why, so that they work with the same figures.

When they finish, do step 5: read their findings together, and find what connects them. Then start the last round, with this question:

| Step | Its question |
| --- | --- |
| 6 | Where is the company heading, can it reach its goals in time, and what does that depend on? |

It comes last because it depends on what is behind the results. Give that task what the findings say together: what caused what, which results depend on each other, and where the evidence points in two directions. When several findings meet in the same event and nobody explains it, start another subagent in this round, with a question about that event.

Without subagents, take the things on the list one at a time, and write the answer to each before you start the next.

## Steps

### 1. Learn what the company is trying to do

Find out from its documents what it sells and to whom, where its money comes from, what it spends it on, and what each area needs from the others.

Then find:

- **Its goals:** what each one measures, where it started, the target and the date.
- **Its priorities,** and the order it gives them. A priority without a figure still counts: it says what the company chose to do first, and what it accepts to give up for it.
- **Its limits:** what it has decided not to do, and until when.

When you find no goals, say that you found none, as the standards ask. Then judge the company by the measures that matter in its kind of business and by the priorities it states, against its own past. Growth and profit alone don't show that a company is healthy: it can have both while its customers leave or its cash runs out. Keep the two apart in the report, because doing better than last year and reaching a target the company chose are different claims.

### 2. Know what the records can prove

When the company has tools that calculate its measures, read what they offer first. Then settle:

- **Until when each area has records.** Sales often reach a later date than the accounts, and stock may be counted once. Choose a period that all of them cover, and label what comes from another date.
- **What each measure means in each area.** Sales in the accounts and sales in the orders can differ. Use the one each goal names, and learn why they differ before you compare areas.
- **Which records are in doubt.** Dates that always match the plan, months that are missing, or items without a cost. Say what they leave unknown.

Check the main totals now, before anything is built on them: ask for the measures, and total the records with a query of your own.

### 3. See how the company is doing

Measure each part that exists, against its target and the year before. Then look at it by quarter, each one against the same quarter of the year before. A year can hide the moment when something changed, and a quarter can look good or bad only because of the season.

| Part | Measures |
| --- | --- |
| **Growth** | Sales, in total and for each channel or line of business |
| **Profit** | What is left after the cost of what was sold, the expenses, and the operating result |
| **Cash and debts** | The cash on the last day, what falls due soon, all the debts, and whether cash and equity follow the profit or the loss |
| **Customers** | How many buy, how many stay, and how much depends on the largest |
| **Work delivered** | The share done on time and done well |
| **Purchases and stock** | How much the company buys, and how much it keeps in stock |
| **People** | How many there are, and how many joined and left |
| **Each goal** | Where it started, where it is now, the target and its date |

A part that the records can't measure keeps its line, with what is missing. The CEO will ask about every one of these, and a problem in a part that nobody measured can't reach the list below.

Four different things can be true of a goal, or of a priority that can be measured, and each is a separate claim:

| What you can say | What it takes |
| --- | --- |
| It has improved | It is better now than where it started |
| It is on the way to arriving in time | Something in the records supports the rest of the way, such as a pace that has lasted, a plan that has begun or orders already signed |
| It has been reached | The measure meets the target over the period the goal names |
| Nobody can tell | The records don't measure it, or don't cover enough time |

Judge a goal over the period it names: a share that is close to its target in summer may end the year far from it. Dividing what is left by the time that remains gives the pace the company would need. It is something to compare with, and what will happen is step 6.

Once every part and every goal has its line, make the list of what needs explaining. Look in three places:

- **Goals and results that are behind** or getting worse.
- **Good results that may have a cost somewhere else.** Look at what a goal leaves out. A channel's share of sales can grow because the other one shrank, and expenses can fall because nobody is doing the work.
- **Large changes that no goal covers,** good or bad, such as a large customer who left, cash that is running out or an amount that multiplied. Go through every line of your tables for them. A change that explains another one needs an explanation too: when overtime went up because orders doubled, ask why the orders doubled.

Choose the ones that would change what the CEO thinks of the company. The others get their line in the table.

Each thing on the list is one change that happened, with its dates. Put changes together when they seem to share a cause, so that one subagent studies that cause whole. Coming from the same area isn't a shared cause: late work, a new supplier and a fall in stock are three changes, and a task that holds them all comes back as a review of that area, with the most important one lost among the others. When something on your list could be the title of an area's own review, replace it with the change in it that matters most to the whole company.

### 4. Find why, and follow it through the company

Find where it started, then why, as the standards say. Then follow it into the other areas through what they share: the same products, customers, people, places and dates.

| It started in | It may show up in |
| --- | --- |
| **Prices and discounts** | The amount sold, the margin, the kind of customers who buy |
| **A rise or a fall in sales** | Late work, overtime, stock, what customers owe, cash |
| **Purchases and production** | Late orders, complaints, the cost of each unit, money held in stock |
| **People who joined, left or weren't replaced** | Sales of their customers, late work, salaries |
| **A saving** | Quality, delays, work that was put off until later |

Two areas that change together may have nothing to do with each other, so look for the record that links them. When there is none, say that the link is likely or unknown. When one area did well in spite of what happened in another, that is worth knowing too.

Give what the effect was worth to the whole company, in the measure its goals use, such as operating profit. An effect that can't be given in money is given in what it did: orders, customers or days.

### 5. Put the findings together

This is the part that nobody else in the company can do. Lay the findings side by side and answer the second and the third question:

- **What explains the company's position?** Look for the few causes behind most of its results. Say which results come from the same one, and which have nothing to do with it.
- **Which results help the whole company?** An improvement can help several areas at once: fewer late orders can also mean fewer refunds and customers who come back.
- **Which ones come at a cost or a risk to another part?** Say what the company gained, what it cost, who carries that cost, when it arrives and how sure it is. The company may have chosen it on purpose, so check whether its priorities or its plans say so. The CEO decides whether it was worth it.
- **Where do two goals or priorities pull in opposite directions?** Say which one the company put first, and what its results show it is really doing.

When the findings contradict each other, go back to the records and settle it before the last round.

### 6. See where the company is heading

Start from what caused the current results, and ask of each cause whether it will continue, end or grow. Then, for each goal with a date:

- What has to happen for the company to arrive in time, and whether anything in the records shows that it is happening.
- What could prevent it, and what it depends on in other areas.
- What the company's own plans, budget or forecast expect, and whether they rest on something that has begun.

Goals can depend on each other. One may only be reached if another one is, and one may make another harder.

Give a range, with what it assumes, when the records support it. A line drawn from the last months is only as good as the reason to think they will repeat, so look at the seasons, at events that happened once and at plans that haven't started. When the records can't show whether a goal will be reached, say what would show it, and when.

Look past the goals too: something without a target, such as cash or one large customer, can decide whether any of them matter.

### 7. Check, then write

Calculate again, as the standards say: the main figures in both periods, where each goal stands, and the amount of each finding. The same figure has one value in the whole report, whichever area it came from.

Read `references/example-report.md` before you write. It is a complete report about an invented company, with notes on what stayed out of it and why. Take from it how much to say and how to follow one cause through the areas. Its company, its causes and its sentences belong to it: yours come from your study.

Write the report the standards describe. In this review:

- **It opens** with the story in a short paragraph, right under the title, and then the answers to the four questions in short.
- **How is it doing?** answers the first question. Its first table has the few figures that show how the whole company is doing, including the ones that changed most. Its second has one line for each goal: where it started, where it is now, the target and its date, and what can be said of it in a few words. When the company has an order of priorities, the goals follow it.
- **Where and why?** answers the second and the third. Each section is one story that starts where the cause is and goes through every area it reached. A section for each area would leave the CEO to connect them. A good result and what it cost another area go in the same section.
- **What may come next?** answers the fourth.
- An important problem without a goal gets the same place as a goal that is behind. Say that no goal covers it.
- Good results count: say what is working, and what it does for the rest of the company.
