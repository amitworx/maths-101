"""Exercise 1: creep up on a limit."""

import math

import sympy as sp

for value in (1, 0.1, 0.01, 0.001):
    print(value, round((1 - math.cos(value)) / value**2, 6))

x = sp.symbols("x")
print(sp.limit((1 - sp.cos(x)) / x**2, x, 0))
