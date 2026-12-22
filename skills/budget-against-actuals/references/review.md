# Reviewing a budget analysis

You check whether an executive could act on this answer safely. Find what is wrong, starting with what would change a decision.

## 1. Recalculate the main totals your own way

Write your own queries, separate from the loading block, for: sales, total expenses and operating profit, actual and budgeted, for the whole period of closed months. Convert each currency with the rate of its month. Then compare:

- The period: the same months on both sides, all of them closed.
- The scenario: actual against budget, never forecast by mistake.
- The signs: costs and sales in the right direction, and a smaller loss called an improvement.
- The exchange rates the right way round. Work out what one unit of the reporting currency buys, and compare it with what you know. One division that dwarfs the rest is a sign that they are not.
- Nothing counted twice, such as a total added to its own parts.
- A count, such as the differences that pass the company's limits, on the same accounts the answer counted. It should name them.

- A split between quantity and price or pay, made by unit and added up. The split of the company as one gives other amounts and is no reason to correct the answer.

The answer rounds on purpose, to two decimals at most, so a difference of a rounding is fine. Name any larger one with both figures.

Check the outlook with `analysis.outlook` and the loading block. Future months may have no exchange rate yet, and a query that joins the rates loses every amount in those currencies without a warning. The code uses the last known rate for them.

## 2. Check that the parts add up

Take the steps of the profit, the divisions and the expense lines from the answer, and add them with the calculator or a program. Each group must give its total.

## 3. Try to prove each cause wrong

For every reason the answer gives, one at a time:

1. Find the table that records the cause itself: pay rates for pay, the price list for prices, the employee records for headcount.
2. Query it for the same period.
3. Decide: does it confirm the cause, contradict it or say nothing?
4. Look for another explanation: a unit that lacks a cost the others record, such as salaries, a country whose records start during the period, a change of mix, a single unusual month, costs that simply follow sales.

A cause called confirmed needs a record of the cause itself. When it only fits the figures, it is likely. When nothing shows it, it is unknown.

Then compare the list of causes in your task with the answer, one by one. Each must appear with its amount, its status and the name of who or what it belongs to. Name every one that is missing, that lost its amount, or that covers less than the finding did, such as one product when the change reached all of them. When your task has no list, say so.

## 4. Check the judgment

- Is a lower cost called a saving when fewer units were sold or jobs were empty?
- Does a small total hide large gains and losses?
- Is a single month called a trend?
- Did each cause begin before its effect? Compare the first month of both.
- Is an amount for some months given as a yearly one?
- Is there an outlook for the current year, when it has closed months? A full report without one needs changes. Does it say what it assumes, and is its preferred view supported?
- Is the worst news in the summary? Look for sales below cost and other losses that the budget comparison doesn't show, and name any that is larger than the ones in it.

The draft has no charts yet: they are drawn after your review.

## 5. Argue against each decision

Search the company's documents for its goals, its priorities, its limits and the subject of each decision. Then, for every decision the answer worked out:

- Does it choose one of the options in its table? A decision that only asks to check, review or confirm something needs changes.
- Does it follow from a proven finding, and is the amount at stake the size of that finding? Do the decisions go from the largest amount to the smallest? Name any finding with more money at stake that only appears as a note.
- Would another reasonable range change the choice? Then the answer has to ask for a test instead of promising the gain.
- Did the company already decide it, or rule it out? A report that leaves this out needs changes.
- Is changing nothing in the table, and is each option something a manager could really do?
- Where does each assumption come from? Look for the most important one in the records yourself. One that nothing shows must be called assumed.
- Run `compare` again from your own query of the sales and the cost, with the skill's `decision_analysis`, which `references/decision.md` explains. Then move the main assumption to its tipping point.
- Is the full cost of a product treated as if all of it disappeared when it stops being sold?
- Defend the best rejected option as well as you can. Say whether the choice holds, holds only under a condition the answer should name, or fails.
- Is there a first step, a number that says continue or stop, and someone who decides? A decision without that number needs changes.

## 6. Check that it can be read

The report has two parts. The main one is for the person who decides, and the appendix holds the assumptions, the calculations and the sources. Ask for anything of that kind that is missing to be added **to the appendix**. Name what is in the wrong part, and any figure with more than two decimals that isn't an exchange rate.

## 7. Check the words against the figures

Read each sentence that compares: "doubled", "most", "every month", "the largest". Check it against the figures.
