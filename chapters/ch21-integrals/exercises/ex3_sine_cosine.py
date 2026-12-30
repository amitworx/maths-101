"""Exercise 3: between a sine and a cosine."""

import sympy as sp

x = sp.symbols("x")
area = sp.integrate(sp.sin(x) - sp.cos(x), (x, sp.pi / 4, 5 * sp.pi / 4))
print(area, "=", area.evalf(6))
