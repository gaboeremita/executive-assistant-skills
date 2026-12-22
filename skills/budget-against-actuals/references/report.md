# Writing the answer

The reader decides with it. They read the summary first, and may read nothing else.

## Style

- **Headings say the finding**, such as "Weak sales in every month cost $1.6M", so the headings alone tell the story.
- Start each section with its conclusion, then the evidence.
- Plain words. Write "$1.6M below budget (3.4%)", with the period and the currency clear. Explain a finance term the first time.
- **Two decimals at most.** Round what people read, and calculate with the exact figures: £64K or £6.24M for large amounts, £24.51 for the price or cost of one unit, 17.1% for a percentage. Only exchange rates keep more. The same way everywhere, in the text, the tables and the appendix, also when a finding brings more.
- Bad news goes first and in plain words, together with the main result.
- Keep facts, estimates and your own judgment apart, each called by its name.
- Every sentence has a figure, a cause, a consequence or a decision.

## The short answer

For a question about one line or one doubt:

1. The answer, with the amount and the percentage.
2. What it is made of, in two or three points with their amounts.
3. Why, with the status of each cause, and what the data can't show.
4. What to do or whom to ask, when something follows from it.

One chart when it shows something the text can't. Finish with the period, the currency and the source.

## The full report

It has two parts. **The report**, sections 1 to 9, is for the person who decides: findings, causes and choices. **The appendix** is for the person who checks it: every assumption, calculation and source. In the report, one sentence points to the appendix where someone could ask "how do you know?".

**1. Executive summary.** At most half a page. The answer to the question in one sentence. The three to five figures that matter, against the budget and against the year before. What drove the result. When an amount that won't repeat changed it, such as a refund, the result without that amount. The largest loss the investigation found, with its amount and the products, customers or unit it comes from, even when the budget planned for it or has no line for it. How the year will end. Then the decisions you ask for, each in one line with its effect on profit, and the company's goal it serves.

**2. Results against the budget.** A table of every main line down to profit, including taxes, so the reader can add them up: actual, budget, difference, percentage, whether it helped profit, and last year. Two or three sentences on what stands out, and how many months and accounts passed the company's limits, with the accounts that were counted.

**3. What changed the profit.** The steps from the budgeted to the actual profit, from the largest. *Chart: a waterfall of `profit_bridge`, with `step`, `amount` and `is_total`.*

**4. Sales and margin.** What came from the quantity sold, and what from price and mix. Whether each sale left more or less, and a table of the product groups or channels sold for less than they cost, with their sales and their loss. Lasting or not. *Chart: lines of actual and budgeted sales by month.*

**5. People and expenses.** The lines that moved most. For each: a saving, a delay, or unknown. Salaries by number of people and by pay. *Chart: flat bars of the difference of each expense line.*

**6. Results by division.** Who gained, who lost and why, including what cancels out in the total. *Chart: flat bars of the difference in operating profit by unit, ordered.*

**7. How the year will end.** Always there when the current year has closed months, whatever year the question is about. Each view with its assumption, the one the evidence supports, and what would change it. Say up to which month the results are real and, when later exchange rates are unknown, that the last known ones were used, from which month, and how far the result moves if they change. *Chart: bars of operating profit in each view, with the budget as the reference line.*

**8. Risks.** What could make it worse, how large it is, and the sign to watch for. Only risks that follow from the findings.

**9. Decisions.** From the largest amount at stake to the smallest. Each decision that was worked out gets its own heading, which says what to do, and these parts:

1. **What you ask for**: the option you chose from the table, in one sentence that can be approved or rejected, and who approves it. When something still has to be checked, choose the option that holds up best today, and make the check its first step. When the company had already decided it, name the document and its deadline, and ask for what is left to decide.
2. **The options**, in one table, with changing nothing first: the effect on a year's profit, the worst and the best case, and in a few words what has to be true or why it was rejected.
3. **Why this one**: the goal or priority it serves, how sure you are, and the strongest argument against it.
4. **What would change it**: only the assumption that matters most, and its tipping point, in plain words, such as "this stops being the best choice if more than 30% of the buyers leave".
5. **How to start**: the first step, the figure that says continue or stop, who does it, and the dates.

*Chart, for the largest decision: flat bars of `profit_change` by option.*

The other decisions share one table: the decision, the finding behind it, the amount at stake, who decides, and by when.

- When a cause is unknown, name the choice that waits, the one question that settles it and who can answer it. An unknown cause never leads to a cut.
- The amount at stake is the size of the finding. Call it a possible gain only when `compare` shows how much of it can be recovered, and always with its worst case.
- A result that rests on an assumed figure says so next to it. When another reasonable assumption would change the choice, the decision asks for a test, and the summary gives the amount at stake without promising the gain.
- Name a role, and propose dates as proposals.
- Checks of the records and the data go together in one last row.

**Appendix.** Under its own heading, after section 9:

- **Assumptions:** for each decision, a table with every option and the `assumptions` that `compare` returned, and whether each was measured, estimated or assumed, from what.
- **Calculations:** how the figures that need it were worked out, the other tipping points, and small differences between two sources.
- **Method, sources and limits.** The period, the currency and how amounts were converted, the records used, what was estimated, what the data can't prove, and the questions still open with who can answer them. When the assistant's own rules ask for a list of sources, this section is that list.

Leave out a section when nothing in it matters, say so in one line of section 2, and number the ones you keep without gaps. A table shows each cause that matters with its status and evidence, in the section it belongs to.

## Charts

- Prepare the table of each chart first, in the order it will be read, and draw it once. A chart that was drawn and has no line in the text still appears at the end of the reply.
- Draw them from the `resultId` of a program or of a subagent's finding.
- Order rows as they should be read, and write months as `Jul 2025` in the program: `pd.to_datetime(table["month"]).dt.strftime("%b %Y")`.
- The title says what is shown, with the period and the currency.
- Right after the sentence it supports, write the line `show_chart` gave you for it, such as `[chart:k3x9qa]`, alone and exactly as it came. That line is the chart: the reader sees the picture there.

## Before you deliver

- Every cause on the list from step 5 is in the report, with its amount, its status and its name. A cause that reached several products, customers or units says how many.
- The figures in the text, the tables and the charts agree.
- The parts add up to the totals, and each group of gains and losses comes from the same line.
- A unit whose profit lacks costs is called out wherever units are ranked or compared with last year.
- An amount for part of a year says which months it covers. Work out the yearly amount before calling it yearly.
- Words match the figures: "doubled" means 2 times, "most" means more than half.
- Every cause has a status, and every recommendation follows from a finding.
- Every recommendation fits the company's goals and priorities, or says plainly why it departs from them.
- Each decision names the option it chooses, and they go from the largest amount at stake to the smallest.
- No figure has more than two decimals, apart from exchange rates.
- Sections 1 to 9 hold no table of assumptions, no formula, and no name of a table or a column.
- The first words are the title. The text never mentions the review, the draft, the subagents, corrections or the steps behind the report, except to say which part is unchecked when the review failed.
- The summary holds the worst news in the report. Look through every finding for a larger loss than the ones it names.
- Each limit of the data is explained once, where it matters most.
