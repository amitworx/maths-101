"""Expanding higher powers."""

import sympy as sp

a, b = sp.symbols("a b")

for power in range(5):
    expanded = sp.expand((a + b) ** power)
    numbers = sp.Poly(expanded, a, b).coeffs()
    print(power, [int(n) for n in numbers])
