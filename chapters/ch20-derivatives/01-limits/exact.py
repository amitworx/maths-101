"""Exact limits with SymPy."""

import sympy as sp

x = sp.symbols("x")
print(sp.limit(sp.sin(x) / x, x, 0))
print(sp.limit((x**2 - 9) / (x - 3), x, 3))
print(sp.limit((1 + 1 / x) ** x, x, sp.oo))
print(sp.limit(1 / x, x, 0, "+"), sp.limit(1 / x, x, 0, "-"))
