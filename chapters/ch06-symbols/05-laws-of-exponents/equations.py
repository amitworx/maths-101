"""Storing an equation and testing it."""

import sympy as sp

x, n = sp.symbols("x n", positive=True)
law = sp.Eq(x**n * x**3, x ** (n + 3))
print(law)
print(sp.simplify(law))

guess = sp.Eq(x**2 * x**3, x**6)
print(guess)
print(guess.subs(x, 2))
