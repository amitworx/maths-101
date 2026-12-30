"""Exercise 4: a parabola through three points."""

import numpy as np

x = np.array([1, 2, 4])
y = np.array([4, 9, 31])
A = np.array([x**2, x, np.ones(3)]).T
a, b, c = np.linalg.solve(A, y).round(6)
print(f"y = {a:g}x² {b:+g}x {c:+g}")
