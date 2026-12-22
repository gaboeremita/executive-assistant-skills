# Loading the data

The code works with any company. You tell it where that company keeps its budget.

## What it needs

**Figures**, one row for each month, unit, account, scenario and currency:

| Column | What it holds |
| --- | --- |
| `month` | The month, as `2026-03` |
| `unit` | The division, country, subsidiary or cost centre the amount belongs to |
| `account` | The account's number or code, as in the accounts table |
| `scenario` | `actual`, `budget` or `forecast` |
| `currency` | The currency of the amount |
| `amount` | The total |

It can have more columns to split by, such as `department`. Add one only for the program that needs it, since it multiplies the rows.

**Accounts**, one row for each account:

| Column | What it holds |
| --- | --- |
| `account` | Its number or code |
| `parent` | The account it adds up to, empty for the ones at the top |
| `name` | Its name |
| `operator` | `+` when it adds to its parent, `-` when it is taken away, `~` when it counts for nothing |
| `kind` | `money`; `quantity` for amounts that add up over months, such as units; `level` for ones that don't, such as headcount |

**Rates**, only when there are several currencies: `month`, `currency` and the rate, in a column whose name says which way it goes. Read what the company's table holds before you name it:

| Name the column | When it holds | Example, reporting in pounds |
| --- | --- | --- |
| `currency_per_reporting` | How many units of the currency one unit of the reporting currency buys | 1 pound buys 13.5 kroner: `13.5` |
| `reporting_per_currency` | What one unit of the currency is worth in the reporting currency | 1 krone is worth 0.074 pounds: `0.074` |

Every program prints the rates it used in words, such as "1 GBP = 13.5 NOK". Compare them with what you know about those currencies before you use any figure.

The same rate converts the actual and the budgeted amount of a month, so the differences leave out the effect of exchange rates. Say so in the report.

## How to map a company

1. Read the description of the finance tables: the amounts, the accounts, the units, the scenarios and the exchange rates.
2. List the accounts with their parents, operators and types. Find the lines you need: sales, cost of products, expenses, operating profit, net income, and units and headcount when there are any.
3. List the scenarios, and the first and last month of each. The last month with actual results closes the analysis.
4. Check whether amounts are kept by month and whether costs are stored as positive figures. The tree of accounts needs the signs as the company keeps them.

## The loading block

Write it once and run it once. `analysis`, `figures` and the imports stay ready for your next programs, so go straight to the methods in those. When a program says that `analysis` is not defined, run the block again, unchanged. A shared block runs again by itself. Total the amounts in the query, so one row holds everything the columns tell apart. Load the months you compare, the same months a year earlier, and the current year for an outlook.

```python
from budget_analysis import BudgetAnalysis, read_all

figures = read_all(
    query_function,
    sql="""
        SELECT to_char(f.date, 'YYYY-MM') AS month, u.name AS unit, f.account_id AS account,
               s.name AS scenario, u.currency AS currency, SUM(f.amount) AS amount
        FROM ...
        WHERE f.date >= '2024-07-01' AND f.date < '2026-07-01'
        GROUP BY 1, 2, 3, 4, 5
    """,
    order_by=["month", "unit", "account", "scenario", "currency"],
)
accounts = read_all(query_function, sql="SELECT ...", order_by=["account"])
rates = read_all(query_function, sql="SELECT ..., AVG(rate) AS currency_per_reporting FROM ...", order_by=["month", "currency"])

analysis = BudgetAnalysis(
    figures, accounts,
    period=("2025-07", "2026-06"),
    profit="Net Income",
    reporting_currency="USD",
    rates=rates,
)
```

- `query_function` is the function of the tool that runs SQL. Pass any other argument it takes, such as the name of the database, to `read_all` by name.
- `read_all` brings every row. When the tool has an argument for how many rows it returns, give it a large number and `page_size` the same one, such as `rows=100000, page_size=100000`, so that one query brings them all. Otherwise it goes a page at a time, and `order_by` lists the columns that together tell each row apart.
- `profit` is the line that decides what is good or bad. Use the last profit line the company budgets.
- Write the query in the SQL of that database.

Choose this skill when you run the program with the block, so that it can import `budget_analysis`.

## When it stops with a DataProblem

It stops when the data would give a wrong answer, and says what is wrong. Correct the query or the mapping it names. When the data itself is at fault, such as a month without a budget, shorten the period or leave out that part, and say so in the answer.
