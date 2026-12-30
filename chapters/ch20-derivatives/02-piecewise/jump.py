"""A function with a jump."""

import sympy as sp

t = sp.symbols("t")
parking = sp.Piecewise((40, t <= 2), (90, True))

print("from the left: ", sp.limit(parking, t, 2, "-"))
print("from the right:", sp.limit(parking, t, 2, "+"))
print("at 2 hours:    ", parking.subs(t, 2))
