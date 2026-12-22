"""Compares a company's actual results with its budget.

A program gives it the company's figures, account tree and exchange rates, and
gets back tables ready to read and to chart. It holds nothing about any one
company: accounts, thresholds and periods are arguments.
"""

from .analysis import BudgetAnalysis
from .errors import DataProblem
from .pages import read_all

__all__ = ["BudgetAnalysis", "DataProblem", "read_all"]
