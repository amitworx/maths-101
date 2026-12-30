"""The four programs, put right."""

import sympy as sp

x = sp.symbols("x")
expression = 4 * x + 1

print(sp.Rational(2, 3))
print(expression.subs(x, 5))
print(expression.subs(x, 10))
print(sp.simplify(x * (x + 3) - (x**2 + 3 * x)) == 0)
