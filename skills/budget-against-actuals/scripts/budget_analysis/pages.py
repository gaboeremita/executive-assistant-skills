"""Fetches every row of a query from a tool that returns a limited number of them."""

import pandas as pd

from .errors import DataProblem


def read_all(query, sql, order_by=(), page_size=200, **arguments):
    """All the rows of `sql`, in one page when they fit and in several when they don't.

    `query` is the function that runs SQL, which takes it as `sql`. `order_by`
    lists the columns that together tell every row apart, which only several pages
    need. `arguments` go to
    `query` as they are, such as the name of the database.
    """
    statement = sql.strip().rstrip(";")
    count = query(sql=f"SELECT count(*) AS row_count FROM ({statement}) AS counted", **arguments)
    expected = int(count["row_count"].iloc[0])
    if expected <= page_size:
        rows = query(sql=statement, **arguments)
        if len(rows) == expected:
            return rows
    if not order_by:
        raise DataProblem(f"The query has {expected} rows and they don't fit in one page. List in order_by the columns that tell every row apart, or ask the tool for more rows and give page_size the same number.")

    pages = []
    fetched = 0
    while fetched < expected or not pages:
        page = query(
            sql=f"SELECT * FROM ({statement}) AS paged ORDER BY {', '.join(order_by)} LIMIT {page_size} OFFSET {fetched}",
            **arguments,
        )
        pages.append(page)
        fetched += len(page)
        if page.empty:
            break

    if fetched != expected:
        raise DataProblem(f"The query has {expected} rows and {fetched} arrived. Run the program again.")

    filled = [page for page in pages if not page.empty]
    rows = pd.concat(filled, ignore_index=True) if filled else pages[0]
    if rows.duplicated(order_by).any():
        raise DataProblem(f"Several rows share the same {', '.join(order_by)}. Total the amounts in the query, or add the column that tells them apart to order_by.")

    return rows
