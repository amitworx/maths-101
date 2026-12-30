"""Multiply a matrix by a vector."""

import numpy as np

A = np.array([[2, 1], [0, 3]])
v = np.array([3, 4])

print(A @ v)
print(3 * A[:, 0] + 4 * A[:, 1])
