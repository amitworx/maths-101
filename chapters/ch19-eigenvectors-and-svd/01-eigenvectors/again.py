"""Repeat a matrix, and the strongest direction wins."""

import numpy as np

A = np.array([[2, 1], [1, 2]])
v = np.array([1.0, 0.0])

for step in range(1, 9):
    v = A @ v
    v = v / np.linalg.norm(v)  # keep the length at 1
    if step % 2 == 0:
        print(step, v.round(4), "stretch:", np.linalg.norm(A @ v).round(4))
