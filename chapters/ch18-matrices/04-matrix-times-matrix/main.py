"""Multiply two matrices."""

import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[0, 1], [5, 2]])

print(A @ B)
print("top left by hand:", 1 * 0 + 2 * 5)
print(A * B)
