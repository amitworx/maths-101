"""Exercise 4: a polynomial with chosen roots."""

import sympy as sp

x = sp.symbols("x")
p = sp.expand((2 * x - 1) * (x + 3) * (x - 4))
print(p)
print(sp.solve(p, x))
