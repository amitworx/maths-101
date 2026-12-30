"""The area, found in two ways that agree."""

import numpy as np
import sympy as sp

x = sp.symbols("x")
print(sp.integrate(2 * x - x**2, (x, 0, 2)))

points = np.linspace(0, 2, 101)
print(np.trapezoid(2 * points - points**2, points).round(3))
