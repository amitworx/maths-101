"""Expanding brackets."""

import sympy as sp

a, b, x = sp.symbols("a b x")

print(sp.expand((a + b) ** 2))
print(sp.expand((a - b) ** 2))
print(sp.expand((a + b) * (a - b)))
print(sp.expand((x + 3) * (x + 5)))
