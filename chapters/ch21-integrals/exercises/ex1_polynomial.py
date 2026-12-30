"""Exercise 1: one integral in two ways."""

import numpy as np
import sympy as sp

x = sp.symbols("x")
print(sp.integrate(3 * x**2 - 4 * x + 1, (x, 0, 3)))  # x³ - 2x² + x at 3

points = np.linspace(0, 3, 1001)
print(np.trapezoid(3 * points**2 - 4 * points + 1, points).round(3))
