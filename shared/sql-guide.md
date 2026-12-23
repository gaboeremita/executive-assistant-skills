# SQL guide

A query can run without an error and still return a wrong total. This guide is for the queries you write yourself. When the company's tools calculate a measure, such as net sales, ask them for it, and write SQL for what they leave out.

## Get the right rows

- **Know what one row is** before you join tables or add anything up: an order, one line of an order, the budget of a month.
- **Join a column of one table with a column of the other,** and use the whole key. When it has two columns, such as month and currency, join on both.
- **Total before you join when amounts would repeat.** An amount counts once for every row it matches: a seller's target joined with their hundred sales counts a hundred times. Total each table by what they share, such as seller and quarter, and join the two totals.
- **Compare the main total before and after the joins.** When it changed, a join repeated rows or lost some. Find which one before you go on.
- **Count by number.** In a table with one row for each line, orders are `count(DISTINCT order_number)`. Group customers, sellers and other people by their number as well as their name, because names repeat.
- **An average price is the amount divided by the units.** The average of the prices on the lines counts one unit as much as a hundred.
- **Keep the rows without a match** with `LEFT JOIN`, such as products without sales. Write conditions on the second table in its `ON`: in `WHERE` they remove those rows.
- **Find what is missing** with `NOT EXISTS`, such as customers who didn't buy again. `NOT IN` returns nothing at all when its list holds a blank.

## Keep it fast

- **Filter dates as a range on the column itself,** from the first day up to the day after the last: `sold_on >= '2026-01-01' AND '2026-04-01' > sold_on`. It includes the whole last day, and it can use an index, which a function around the column prevents.
- **Filter and total first, then join** the smaller results.
- **Compare periods side by side:** group once by customer or product, with one column for each period, such as `sum(CASE WHEN year = 2026 THEN amount ELSE 0 END)`. Joining a table with itself pairs every row of one period with those of the other.
- **Join a table of totals** where a subquery would run again for every row.

## Bring back what answers the question

- Return the table you will compare or show, already grouped, with only the columns you use. For the largest ones, order by the amount and limit the rows, and ask for the total of all of them too.
- Read single records for the few that explain a cause: the orders of one customer, the price changes of one product.
- When a query is refused for its size or stopped for its time, group it further or filter it more. The same rows in several pages cost as much and tell no more.
- When nothing comes back, check the values you filtered by before you conclude that there is nothing.
