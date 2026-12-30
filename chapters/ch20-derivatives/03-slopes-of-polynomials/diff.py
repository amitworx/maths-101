"""Derivatives of longer polynomials."""

import sympy as sp

x = sp.symbols("x")
f = 2 * x**3 - 5 * x**2 + 4 * x - 7

slope = sp.diff(f, x)
print(slope)
print("slope at x = 2:", slope.subs(x, 2))
print("second derivative:", sp.diff(f, x, 2))
