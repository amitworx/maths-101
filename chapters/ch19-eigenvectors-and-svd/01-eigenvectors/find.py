"""Find eigenvalues and eigenvectors with NumPy."""

import numpy as np

A = np.array([[2, 1], [1, 2]])
values, vectors = np.linalg.eigh(A)

print("eigenvalues:", values.round(6))
for i, value in enumerate(values):
    v = vectors[:, i]  # each COLUMN is an eigenvector
    print(np.allclose(A @ v, value * v), abs(v).round(4))
