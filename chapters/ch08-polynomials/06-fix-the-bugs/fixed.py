"""The five sums, put right."""

import math

import sympy as sp

x = sp.symbols("x")

print(sp.solve(sp.Eq(x**2, 25), x))
print(sp.expand((x + 2) ** 2))
print((x**2 - 5 * x + 6).subs(x, 3) == 0)
print(sp.div(x**2 + 3 * x + 5, x + 1, x))
print(math.gcd(48, 60))
