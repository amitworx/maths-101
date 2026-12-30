"""Fractions of polynomials that simplify."""

import sympy as sp

x = sp.symbols("x")
fraction = (x**2 + 7 * x + 12) / (x + 3)

print(sp.cancel(fraction))
print(sp.apart((3 * x + 5) / ((x + 1) * (x + 2))))

top, bottom = sp.fraction(sp.cancel((x**2 - 4) / (x**2 + 5 * x + 6)))
print(top, "over", bottom)
