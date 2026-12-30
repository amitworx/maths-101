"""Matrices that everyone should know."""

import numpy as np

print(np.zeros((2, 3)))
print(np.eye(3))
print(np.diag([2, 5, 1]))
print(np.triu(np.arange(1, 10).reshape(3, 3)))
