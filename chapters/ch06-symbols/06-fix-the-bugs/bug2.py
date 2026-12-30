"""A substitution that seems to do nothing."""

import sympy as sp

x = sp.symbols("x")
expression = 4 * x + 1
expression.subs(x, 5)
print(expression)
