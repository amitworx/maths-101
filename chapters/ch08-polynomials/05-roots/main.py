"""Exact roots and decimal roots."""

import numpy as np
import sympy as sp

x = sp.symbols("x")
p = x**3 - 6 * x**2 + 11 * x - 6

print(sp.solve(p, x))
print(sp.factor(p))
print(np.roots([1, -6, 11, -6]).round(6))
