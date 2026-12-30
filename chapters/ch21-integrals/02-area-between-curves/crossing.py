"""Curves that swap places in the middle."""

import sympy as sp

x = sp.symbols("x", real=True)
f = x**3
g = 4 * x

crossings = sp.solve(sp.Eq(f, g), x)
print("crossings:", crossings)
print("without care:", sp.integrate(f - g, (x, -2, 2)))

total = 0
for left, right in zip(crossings[:-1], crossings[1:], strict=True):
    piece = abs(sp.integrate(f - g, (x, left, right)))
    print(f"from {left} to {right}: {piece}")
    total += piece
print("area:", total)
