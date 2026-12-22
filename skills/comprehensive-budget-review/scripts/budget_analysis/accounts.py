"""The account tree: which accounts make up a total, and with which sign."""

import pandas as pd

from .errors import DataProblem

SIGNS = {"+": 1, "-": -1, "~": 0}
KINDS = ("money", "quantity", "level")


def as_key(value):
    """An account number the same way whether it arrived as 56, 56.0 or "56"."""
    if pd.isna(value) or value == "":
        return None
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return str(value).strip()


class AccountTree:
    """`accounts` has one row per account, with the columns:

    account: its number or code
    parent: the account it adds to, blank for the top ones
    name: what the company calls it
    operator: + when it adds to its parent, - when it subtracts, ~ when it does neither
    kind: money, quantity (a count that adds up over months) or level (a count at a moment, such as employees)
    """

    def __init__(self, accounts):
        missing = {"account", "parent", "name", "operator", "kind"} - set(accounts.columns)
        if missing:
            raise DataProblem(f"The accounts lack the columns {', '.join(sorted(missing))}.")

        keys = pd.Series([as_key(key) for key in accounts["account"]], dtype=object)
        if keys.duplicated().any():
            raise DataProblem(f"The accounts repeat {', '.join(sorted(set(keys[keys.duplicated()])))}.")

        self._parents = dict(zip(keys, (as_key(key) for key in accounts["parent"])))
        self._names = dict(zip(keys, accounts["name"].astype(str)))
        self._kinds = dict(zip(keys, accounts["kind"]))
        self._signs = {}
        for key, operator in zip(keys, accounts["operator"]):
            if operator not in SIGNS:
                raise DataProblem(f"The operator of account {key} is {operator!r}. Use +, - or ~.")
            self._signs[key] = SIGNS[operator]

        unknown = {kind for kind in self._kinds.values() if kind not in KINDS}
        if unknown:
            raise DataProblem(f"An account's kind is one of {', '.join(KINDS)}, and these came: {', '.join(map(str, unknown))}.")
        orphans = [key for key, parent in self._parents.items() if parent is not None and parent not in self._parents]
        if orphans:
            raise DataProblem(f"The parents of the accounts {', '.join(orphans)} are missing from the accounts.")
        for key in self._parents:
            self._path(key)

    def __contains__(self, account):
        return account in self._parents

    def find(self, account):
        """The key of an account given by its number or its name."""
        key = as_key(account)
        if key in self._parents:
            return key
        matches = [other for other, name in self._names.items() if name.lower() == str(account).lower()]
        if len(matches) == 1:
            return matches[0]
        if matches:
            raise DataProblem(f"Several accounts are called {account}: {', '.join(matches)}. Give the number of the one you mean.")
        raise DataProblem(f"There is no account {account}.")

    def name(self, account):
        return self._names[account]

    def kind(self, account):
        return self._kinds[account]

    def children(self, account):
        return [key for key, parent in self._parents.items() if parent == account]

    def signs_under(self, account):
        """The account and every one below it, each with the sign it reaches the account's total with."""
        signs = {}
        for key in self._parents:
            path = self._path(key)
            if account in path:
                signs[key] = self._sign_along(path[: path.index(account)])
        return signs

    def effect_on(self, account, total):
        """1 when more of the account makes the total larger, -1 when smaller, 0 when it isn't part of it."""
        return self.signs_under(total).get(account, 0)

    def _sign_along(self, path):
        sign = 1
        for key in path:
            sign *= self._signs[key]
        return sign

    def _path(self, account):
        """The account and its parents, up to the top."""
        path = [account]
        while (parent := self._parents[path[-1]]) is not None:
            if parent in path:
                raise DataProblem(f"The account {parent} is its own parent, through {', '.join(path)}.")
            path.append(parent)
        return path
