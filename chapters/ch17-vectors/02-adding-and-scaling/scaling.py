"""Scaling a vector, and unit vectors."""

import numpy as np

v = np.array([3, 4])
for scalar in (2, 0.5, -1):
    print(f"{scalar:>4} × v = {scalar * v}, length {np.linalg.norm(scalar * v)}")

unit = v / np.linalg.norm(v)
print("unit vector:", unit, "length", np.linalg.norm(unit).round(10))
print("10 steps that way:", 10 * unit)
