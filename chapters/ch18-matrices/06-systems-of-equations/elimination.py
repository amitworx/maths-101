"""Elimination on a table of numbers."""

import sympy as sp

table = sp.Matrix([[2, 3, 520], [1, 5, 540]])
sp.pprint(table.rref()[0], use_unicode=True)
