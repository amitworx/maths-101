"""Four attempts at one area."""

import numpy as np
import sympy as sp

x = sp.symbols("x")

print(sp.integrate(x**2 - 2 * x, (x, 0, 2)))
print(sp.integrate(2 * x - x**2, x))

points = np.linspace(0, 2, 101)
print(np.sum(2 * points - points**2).round(3))
print((np.sum(2 * points - points**2) * 2 / 101).round(3))
