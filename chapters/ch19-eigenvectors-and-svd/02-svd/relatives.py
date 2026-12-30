"""Singular values and eigenvalues are related."""

import numpy as np

A = np.array([[3, 1, 1], [-1, 3, 1]])
singular = np.linalg.svd(A, compute_uv=False)
eigen = np.linalg.eigvalsh(A @ A.T)

print((singular**2).round(6))
print(eigen[::-1].round(6))
