"""Comparing how things are written."""

import sympy as sp

x = sp.symbols("x")
print(x * (x + 3) == x**2 + 3 * x)
