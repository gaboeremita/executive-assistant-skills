"""Compares the options of a business decision by what each does to profit.

A program gives it what each option assumes, with what is sold today when the
options change prices, costs or units, and gets back tables ready to read and to
chart. It holds nothing about any one company.
"""

from .decision import Decision
from .errors import DataProblem
from .options import Effect, Move

__all__ = ["DataProblem", "Decision", "Effect", "Move"]
