"""Undo a matrix with its inverse."""

import numpy as np

A = np.array([[2, 1], [0, 3]])
v = np.array([3, 4])

inverse = np.linalg.inv(A)
moved = A @ v
print(moved)
print((inverse @ moved).round(10))
print((inverse @ A).round(10))
