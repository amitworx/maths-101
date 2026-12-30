"""From exact answers to decimals."""

import sympy as sp

x = sp.symbols("x")
expression = sp.sqrt(x) / x

exact = expression.subs(x, 8)
print(exact)
print(exact.evalf(5))
print(sp.N(exact, 12))
