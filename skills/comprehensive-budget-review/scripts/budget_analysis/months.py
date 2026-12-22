"""Months, whichever way the data writes them."""

import pandas as pd

from .errors import DataProblem


def as_months(values):
    """A column of dates or of months such as "2026-03", as months."""
    text = pd.Series(values).astype(str).str.slice(0, 7)
    if not text.str.fullmatch(r"\d{4}-\d{2}").all():
        raise DataProblem(f"Write each month as 2026-03. This came: {text[~text.str.fullmatch(r'\d{4}-\d{2}')].iloc[0]}.")
    return pd.Series(pd.PeriodIndex(text, freq="M"), index=text.index)


def as_period(period):
    """The months from the first to the last, both included."""
    if isinstance(period, str) or not hasattr(period, "__len__") or len(period) != 2:
        raise DataProblem(f'Give the first and the last month, such as ("2026-01", "2026-12"). This came: {period!r}.')
    first, last = (pd.Period(str(month)[:7], freq="M") for month in period)
    if last < first:
        raise DataProblem(f"The period ends in {last}, before it starts in {first}.")
    return pd.period_range(first, last, freq="M")
