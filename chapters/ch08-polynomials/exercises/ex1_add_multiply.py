"""Exercise 1: a sum and a product."""

import sympy as sp

x = sp.symbols("x")
p = x**2 - 3 * x + 2
q = 2 * x**2 + x - 1
print(sp.expand(p + q))
print(sp.expand(p * q))
