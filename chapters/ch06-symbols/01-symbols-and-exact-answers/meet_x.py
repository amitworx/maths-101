"""Doing algebra with letters."""

import sympy as sp

x, y = sp.symbols("x y")

print(x + x + x)
print(3 * x + 2 * y - x)
print(x * x * y)
print((x + 1) - (1 + x))
