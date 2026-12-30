"""Factoring with SymPy."""

import sympy as sp

x, y = sp.symbols("x y")

print(sp.factor(x**2 + 8 * x + 15))
print(sp.factor(6 * x**2 - 7 * x - 3))
print(sp.factor(x**3 - x))
print(sp.factor(x**2 * y + x * y**2))
print(sp.factor(x**2 + x + 1))
