"""Multiplying two polynomials."""

import sympy as sp

x = sp.symbols("x")
p = 2 * x + 3
q = x + 4

product = sp.expand(p * q)
print(product)
print(product.subs(x, 10), 23 * 14)
