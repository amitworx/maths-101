"""Dividing polynomials, with a remainder."""

import sympy as sp

x = sp.symbols("x")
top = x**3 + 2 * x**2 - 5 * x + 1
bottom = x + 3

quotient, remainder = sp.div(top, bottom, x)
print("Quotient: ", quotient)
print("Remainder:", remainder)
print("Check:    ", sp.expand(bottom * quotient + remainder))

print(top.subs(x, -3))
