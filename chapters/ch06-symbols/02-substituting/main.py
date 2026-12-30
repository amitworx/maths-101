"""Putting numbers in place of letters."""

import sympy as sp

k = sp.symbols("k")
fare = 50 + 18 * k

print(fare)
print(fare.subs(k, 7))
print(fare.subs(k, 0))
print(fare)
