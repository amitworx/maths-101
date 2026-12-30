"""A symbol that got replaced."""

import sympy as sp

x = sp.symbols("x")
expression = 4 * x + 1
x = 5
print(expression)
print(expression.subs(x, 10))
