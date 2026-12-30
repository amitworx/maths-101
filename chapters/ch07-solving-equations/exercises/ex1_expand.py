"""Exercise 1: two expansions."""

import sympy as sp

x = sp.symbols("x")
print(sp.expand((2 * x - 3) ** 2))
print(sp.expand((x + 1) * (x + 2) * (x + 3)))
