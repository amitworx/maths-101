"""The product rule and the chain rule."""

import sympy as sp

x = sp.symbols("x")
print(sp.diff(x**2 * sp.sin(x), x))
print(sp.diff(sp.sin(3 * x), x))
print(sp.diff(sp.exp(-(x**2)), x))
