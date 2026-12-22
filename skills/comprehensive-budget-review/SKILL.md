---
name: comprehensive-budget-review
description: Compares a company's actual results with its budget and explains the difference - whether it stayed within budget, why sales, costs, salaries or profit ended above or below plan, which divisions caused it, how the year will end, and full budget reports for executives. Use it for any question about budget, plan, variance, overspending or underspending. A question about results alone, such as the sales of a month, needs no budget and no skill.
metadata:
  long-task: 'true'
---

# Comprehensive budget review

This method finds where results left the budget, how much each thing moved profit, which causes the data proves, and what to decide next. Its code does every calculation. You choose what to investigate, judge what the figures mean and write the answer.

## Choose the size of the answer

- **A question about one line or one doubt**, such as "why are we under budget on salaries?": do steps 1 to 3 yourself, open the one investigation guide that fits, and write the short answer described in `references/report.md`.
- **A report, a review of the period, or an open question about the whole result**, such as "did we stay within budget last year?" from an executive: do every step.

## Steps

### 1. Settle the question

Decide the period, the part of the company and what the answer is for. "Last year" is the last complete fiscal year. Ask the user when two readings would give different answers and nothing in the conversation or the company's documents settles it. Ask everything in one go, before the analysis starts.

Search the company's documents, one subject at a time, for: the fiscal year, the limits from which a difference must be explained, the goals for the period, any warning about the finance accounts, the strategy and its priorities, and how the company chooses between options. Use the company's own limits. When it has none, ask the user for them.

### 2. Load the data

Open `references/data.md`. Map the company's tables to what the code needs, and write the loading block. Print the names of the accounts and the units at its end. Run it once, as a shared program: `analysis` stays ready for your next programs, and every subagent and the reviewer start with it.

### 3. Run the main comparison

Open `references/method.md`. In one program: the limits of the data, the main lines of the income statement against the budget and, when the data has it, against the year before.

Before going on, check that the exchange rates it prints and the size of the company make sense: a total that dwarfs what the company's documents or its sales records say means the loading block is wrong.

Then decide what matters: the lines that moved profit most, the differences that pass the company's limits, and the ones that cancel each other out.

### 4. Investigate

Give each area that matters to its own subagent, all at once. Leave out the areas where little happened, and say so in the report. In a full report, only the subagent opens the guide of its area: name it in the task, and start the subagents as soon as you know which areas matter.

| Area | Guide for the subagent |
| --- | --- |
| What was sold: how much, at what price, and whether the company could deliver it | `references/investigations/products-and-prices.md` |
| Who bought, on what terms, and through whom | `references/investigations/customers-and-sellers.md` |
| Product cost and margin | `references/investigations/margin.md` |
| People and expenses | `references/investigations/people-and-expenses.md` |
| Divisions, countries or departments | `references/investigations/divisions.md` |
| How the current year will end | `references/investigations/outlook.md` |

A full report always investigates how the current year will end when that year has closed months, also when the question is about the year before: last year's result is known, and this one can still change.

Each task holds: the skill and the guide to open, the question for that area, the period, the names of the accounts it needs, the totals you already have for that area so its parts can be checked against them, the warnings from the company's documents, and what `limits` and `against_last_year` printed.

### 5. Read the findings and go deeper

Check that the parts of each area add up to your totals. Then look for what is still open:

- Two findings that disagree.
- A large difference without a proven cause that some table could still prove.
- A cause that would show up elsewhere too, such as fewer sales and lower commissions, and wasn't looked for there.
- Changes in different areas that began close together. Put their first months in order: what came later can't have caused what came earlier. An earlier change is a likely cause at most until a record links the two.

Start more subagents for those, each with one precise question. When only a person can know the answer, such as whether jobs were left empty on purpose, write it down as a question for the manager responsible.

Then make the list of causes: every cause and every loss that the findings brought back, with its status, its amount, and the name of the customer, product, person or unit it belongs to. When a finding gives a cause no amount, work it out now, or write that the records can't show it. The report is written from this list. A cause leaves it only when it is ruled out, or when its amount is too small to matter, and you say which.

### 6. Work out the decisions

A full report ends in decisions, so weigh them before you write. Choose the ones with the most money at stake whose finding is proven: usually one to three. Put them in order by that amount. A loss counts even when the budget planned for it, and so does money that leaves through a rule nobody follows or a control that is missing. Each finding is a decision of its own: when a larger one would end up as a note under a smaller one, separate them. The rest stay as one line in the report.

Search the company's documents for each: it may have decided the matter already, and then the decision is how to carry it out.

Give each decision its own subagent, all at once. Each task holds: this skill and `references/decision.md`, the decision, the finding with its figures and where they come from, the period and the currency, and what the documents say about it. The subagent opens that guide.

When they return, check that their figures match your findings, and that two decisions don't count the same money twice. Choose for yourself: send a recommendation back as a new task when it ignores a priority of the company or treats an assumption as a fact. When the number at which to stop is missing, work it out with `tipping_points` before you write.

### 7. Have it reviewed

Once the subagents of step 6 have returned, open `references/report.md` and write the full draft, with the options of each decision compared and its appendix. Then ask for a review with this skill and `references/review.md` as its method, together with the period and the list of causes from step 5, copied whole. Only the reviewer opens that guide.

### 8. Deliver

When the review says that a decision has no options compared, or that another part needs a study of its own, start the subagents for it first, and deliver after they return.

Correct what the review proved wrong. An assumption, a calculation or a source that it misses goes in the appendix. The reviewer can be mistaken too, so check each problem first, always with `analysis` and the skill's code. When a new calculation differs from what a subagent brought back, find out why before you use either: currencies left without conversion are the usual reason. The outlook always comes from `analysis.outlook`. Draw the charts now, in the turn that delivers the report, without writing anything before or between them: everything you write reaches the user, and the first words they read are the title. Each one comes back with its own line to write in the text, and that line puts it next to the sentence it supports. Then give the user the complete report. It reads as the first version, because the user never saw the draft. The steps behind it, such as the review, the subagents and figures you calculated again, stay out of it: write only what they proved, and what is still unproven. The one exception is a review that failed or didn't finish: then say which part is unchecked.

## Rules for every answer

1. **Every figure comes from the code or a query.** Charts are drawn from result tables, never from figures you typed.
2. **Say what a difference did to profit.** The code calls it favorable or unfavorable. Favorable means it raised profit, which can still be bad news: spending less on salaries because jobs are empty raises profit today and may lower sales later.
3. **Give every cause its status, with its evidence.**
   - **Confirmed:** a record of the cause itself shows it, such as the pay rates for a rise in pay.
   - **Likely:** the figures fit it, and you looked for another explanation and found none.
   - **Unknown:** the data shows where and how much, and the reason has to come from a person.
4. **A calculation is not a cause.** Cost divided by employees, or sales divided by units, shows that an average moved. It never shows why.
5. **Say what the data can't show** wherever it limits a conclusion, next to that conclusion.
6. **Two decimals at most.** Round what people read, and calculate with the exact figures: £64K or £6.24M for large amounts, £24.51 for the price or cost of one unit, 17.1% for a percentage. Only exchange rates keep more.
7. **The company's own strategy comes first.** A recommendation says which goal or priority it serves. When the company already decided something, say so and help to carry it out.
