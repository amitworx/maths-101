"""Equations with no answer, or with every answer."""

import sympy as sp

x = sp.symbols("x")
print(sp.solve(sp.Eq(x + 3, x + 8), x))
print(sp.solve(sp.Eq(2 * (x + 1), 2 * x + 2), x))
print(sp.solveset(sp.Eq(2 * (x + 1), 2 * x + 2), x, sp.S.Reals))
