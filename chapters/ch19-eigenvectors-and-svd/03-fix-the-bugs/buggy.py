"""Checks that fail for the wrong reasons."""

import numpy as np

A = np.array([[4, 1], [2, 3]])
values, vectors = np.linalg.eig(A)

# Is A times the eigenvector the same as the eigenvalue times the eigenvector?
v = vectors[0]
print(np.allclose(A * v, values[0] * v))

# Can we rebuild a matrix from its SVD?
U, s, V = np.linalg.svd(A)
print(np.allclose(U @ s @ V.T, A))

# Is A minus its largest eigenvalue singular?
print(np.linalg.det(A - values.max()) == 0)
