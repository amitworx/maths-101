"""Exercise 1: a (2, 3) matrix times a (3, 1) column."""

import numpy as np

A = np.array([[1, 2, 0], [3, 1, 4]])
v = np.array([[2], [1], [5]])
print((A @ v).shape)
print(A @ v)
