"""Find where two curves cross."""

import sympy as sp

x = sp.symbols("x")
print(sp.solve(sp.Eq(x**2 - 3, 2 * x), x))
