"""Solving equations with SymPy."""

import sympy as sp

x = sp.symbols("x")

print(sp.solve(sp.Eq(5 * x - 7, 2 * x + 11), x))
print(sp.solve(5 * x - 7 - (2 * x + 11), x))
print(sp.solve(x**2 - 49, x))
print(sp.solve(x**2 - 5, x))

answer = sp.solve(sp.Eq(5 * x - 7, 2 * x + 11), x)[0]
print((5 * x - 7).subs(x, answer), (2 * x + 11).subs(x, answer))
