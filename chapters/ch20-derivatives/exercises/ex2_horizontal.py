"""Exercise 2: horizontal tangents."""

import sympy as sp

x = sp.symbols("x")
slope = sp.diff(4 * x**3 - x**2 + 6, x)
print(slope)
print(sp.solve(slope, x))
