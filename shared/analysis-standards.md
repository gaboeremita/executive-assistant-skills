# Analysis standards

These standards apply to every report on how a company, or one part of it, is performing. The skill you opened says what to study. This file says how to be right about it and how to write it down.

The reader runs an area, such as a director or a vice president. They know their business and may not know finance. They want to know how their area is doing, why, and where to look. What to do about it is their decision.

## Learn the company first

- Search its documents for the goals and targets, the definitions of its figures, the limits from which a difference has to be explained, and the start of its fiscal year. Its own definitions come before the usual ones.
- Look at the tables you can reach before you plan: what each row stands for, the last date they hold, and whether rows are missing or repeated. Study what the data holds, and say which parts of the question it can't answer.
- When there is no target, say that the company set none, and compare with the same period of the year before. Last year is a point of reference: doing better than last year can still be a poor result. When it is unclear whether a rise is good, as with stock, describe the change without judging it.
- Ask the user when two readings of the question would give different answers and nothing in the documents settles it. Ask everything in one go, before you start.

## Get the figures right

- Every figure comes from a query or a program.
- Compare periods of the same length, and complete ones when you can. Compare a period that hasn't ended with the same days of an earlier one, and call it partial. When business goes up and down through the year, compare with the same months of the year before.
- Check each main total against a second source, or with a second query written another way. Parts add up to their total.
- Convert currencies before adding them, and say which rates you used.
- To combine the percentages of several groups, add up the amounts first and divide the totals. Averaging the percentages would count a small customer as much as a large one.
- An average can hide opposite changes. Break it down before you explain it.
- A percentage of a small number moves a lot by chance. Give the number it comes from.
- A figure that stands out may be a mistake in the records. Check the records behind it before you report it.

## Find where, then why

1. Break the difference down by whatever the data has, such as months, products, customers, places, teams or suppliers, until you see where it is concentrated.
2. Look there for a record that explains it: a change of price, a delay, a person who left, a rule that was broken.
3. Look for a second explanation before you settle on the first.
4. See whether the same event shows up in other areas.

Give every cause one of these:

- **Confirmed:** the records show the event, link it to the result through the same products, customers or dates, and let you calculate how much of the result it explains.
- **Likely:** the event fits the figures and the dates, and you looked for another explanation and found none, but that link is missing.
- **Unknown:** the data shows where and how much, and a person has to say why.

The status is about the link. A record that three people left confirms that they left, and leaves open whether sales fell because of it. When several causes add up to one result, give each its own amount and status.

Two things that change together may share a cause, or have nothing to do with each other. What began later can't have caused what began earlier. A calculation, such as cost per unit, shows that an average moved, and leaves the reason open.

Study the causes yourself when one or two places explain the difference. Start subagents when several large differences need their own study: one for each, at the same time. Share the program that made your main tables first, so they start with the same ones. Each task names the skill, for its guides, the difference with its amount, what you already ruled out, the period, and what to bring back: the few findings that explain most of the difference, from the largest, each with its amount, its cause and its status, and the `resultId` of the one or two tables worth a chart.

## Calculate again

Before you write, calculate the main figures of the report again in one new program, from the records, with queries of your own that total them another way than the first time. Correct what differs. This check takes the place of a separate review, so answer right after it, unless the user asked for a review.

## Write the report

Answer these questions, in this order, each in the shape given:

1. **How is it doing?** Everything the reader needs, on one page. Two or three sentences with the answer, what it is made of and the most serious finding. Then one table of the main figures: now, the target, the year before, and how each is changing. One chart when it shows the shape of the period.
2. **Where and why?** One section for each difference that matters, from the most important. Its heading says the finding. One paragraph of four to six sentences holds the amount, where it is concentrated, the cause with its status and evidence, and whether it is a one-off, lasting or unknown. Add one table or one chart when it shows what the paragraph can't. A figure that only supports another one stays out: the reader can ask for it.
3. **What may come next?** One paragraph, only when the data supports it: where the trend leads and until when, with a range and what it assumes.
4. **What needs attention?** A short list of the problems that are growing, the targets at risk and what is still unknown. Each says what is happening, how large it is, which goal of the company it touches and who could explain it, such as: "The north has missed its target three quarters in a row, by £0.4M in the last one. The regional manager can say why." Goals are often written as orders, such as "cut delivery times": say how far the company is from them, and leave what to do about it to the reader.

Finish with **sources and limits**, in two short paragraphs. The first names the records, the period and the documents used. The second has the limits that change how a figure in the report should be read, and can end by naming the database, tables and columns behind the figures. How you calculated and checked stays out: the reader can ask for it.

The reader has a few minutes for the whole report. Your investigation will hold far more than fits, so choose: write each part in its shape, from the findings that matter most. When you have a tool that delivers a report, hand it in with that.

- Importance decides what goes in. Use the company's own limits. When it has none, weigh the amount, the change, the distance from the target and the consequences, and say what limit you used. Something small in money can still matter, such as a safety problem. Leave out the rest, and say in one line that you looked at it.
- The most serious finding goes first, in plain words. Good news that matters comes after it.
- Explain a business term the first time.
- **Two decimals at most:** £64K or £6.24M for large amounts, £24.51 for the price of one unit, 17.1% for a percentage. Only exchange rates keep more.
- Keep facts, estimates and your own judgment apart, each called by its name.
- The text speaks about the company. Names of tables and columns appear only at the end of the sources, and formulas and the steps you followed stay out of the report.

## Charts

Draw a chart when it shows something faster than a sentence would, from a result table:

| To show | Chart |
| --- | --- |
| A change over time, with its target | Lines |
| What took a total from one amount to another | Waterfall |
| Which ones are largest | Bars, in order |
| How two measures move together | Dots |

The title says what is shown, with its period and unit. Place each chart right after the sentence it supports.

## Before you deliver

- The figures agree in the text, the tables and the charts.
- Every cause has its status and its evidence, and every one called confirmed has its link and its amount.
- The opening holds the most serious finding of the report.
- Every limit of the data is explained once, where it matters.
- Someone who reads only the first section knows how the area is doing.
- Every paragraph and table would be missed if it were gone. Take out the ones that wouldn't.
- The report describes problems. It gives no orders and recommends nothing.
