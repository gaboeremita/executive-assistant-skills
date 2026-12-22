"""Puts every amount in the currency of the report."""

import pandas as pd

from .errors import DataProblem
from .months import as_months

BUYS = "currency_per_reporting"
IS_WORTH = "reporting_per_currency"


def convert(figures, rates, reporting_currency):
    """The figures with `value`, their amount in the reporting currency, and
    `rate_is_held`, whether the last known rate stood in for one still to come.

    `rates` has month, currency and one of two columns, whose name says which
    way it goes: `currency_per_reporting`, how many units of the currency one
    unit of the reporting currency buys, or `reporting_per_currency`, what one
    unit of the currency is worth. Only money is converted.
    """
    figures = figures.copy()
    foreign = (figures["kind"] == "money") & (figures["currency"] != reporting_currency)
    figures["value"] = figures["amount"].astype(float)
    figures["rate_is_held"] = False
    if not foreign.any():
        return figures
    if rates is None:
        raise DataProblem(f"Some amounts are in {', '.join(sorted(figures.loc[foreign, 'currency'].unique()))}. Give their exchange rates to {reporting_currency}.")

    known = _known_rates(rates)
    needed = figures.loc[foreign, ["currency", "month"]].drop_duplicates()
    used = pd.DataFrame([_rate(known, currency, month) for currency, month in needed.itertuples(index=False)], columns=["rate", "held"], index=pd.MultiIndex.from_frame(needed))
    keys = pd.MultiIndex.from_frame(figures.loc[foreign, ["currency", "month"]])
    figures.loc[foreign, "value"] = figures.loc[foreign, "value"].to_numpy() / used["rate"].reindex(keys).to_numpy()
    figures.loc[foreign, "rate_is_held"] = used["held"].reindex(keys).to_numpy()
    return figures


def rates_in_words(rows, reporting_currency):
    """What one unit of the reporting currency bought in the last month of each currency, or None when nothing was converted."""
    converted = rows[(rows["kind"] == "money") & (rows["currency"] != reporting_currency) & (rows["amount"] != 0)]
    if converted.empty:
        return None
    last = converted.sort_values("month").groupby("currency").tail(1)
    prices = [f"{amount / value:,.4g} {currency} in {month}" for currency, month, amount, value in zip(last["currency"], last["month"], last["amount"], last["value"])]
    return f"Converted with 1 {reporting_currency} = {', '.join(sorted(prices))}. When a currency is worth something else, its rate is upside down and every figure is wrong."


def _known_rates(rates):
    missing = {"month", "currency"} - set(rates.columns)
    if missing:
        raise DataProblem(f"The exchange rates lack the columns {', '.join(sorted(missing))}.")
    given = [column for column in (BUYS, IS_WORTH) if column in rates.columns]
    if len(given) != 1:
        raise DataProblem(
            f"Name the column of the exchange rates by the way it goes: {BUYS} when it holds how many units of the currency one unit of the reporting currency buys, "
            f"or {IS_WORTH} when it holds what one unit of the currency is worth in the reporting currency."
        )
    rates = rates.rename(columns={given[0]: "rate"})
    known = rates.dropna(subset=["rate"]).assign(month=lambda rows: as_months(rows["month"]))
    if known.duplicated(["currency", "month"]).any():
        raise DataProblem("The exchange rates have several rows for a currency and month. Average them in the query.")
    if (known["rate"].astype(float) <= 0).any():
        raise DataProblem("Every exchange rate has to be above zero.")
    if given == [IS_WORTH]:
        known = known.assign(rate=1 / known["rate"].astype(float))
    return {currency: rows.set_index("month")["rate"].astype(float).sort_index() for currency, rows in known.groupby("currency")}


def _rate(known, currency, month):
    rates = known.get(currency)
    if rates is None:
        raise DataProblem(f"There are no exchange rates for {currency}.")
    if month in rates.index:
        return rates[month], False
    if month > rates.index[-1]:
        return rates.iloc[-1], True
    raise DataProblem(f"The exchange rate of {currency} for {month} is missing, and there are later ones. Find it, or leave that month out of the period.")
