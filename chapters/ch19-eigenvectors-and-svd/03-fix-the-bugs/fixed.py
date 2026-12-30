"""The three checks, put right."""

import numpy as np

A = np.array([[4, 1], [2, 3]])
values, vectors = np.linalg.eig(A)

v = vectors[:, 0]
print(np.allclose(A @ v, values[0] * v))

U, s, Vt = np.linalg.svd(A)
print(np.allclose(U @ np.diag(s) @ Vt, A))

print(np.isclose(np.linalg.det(A - values.max() * np.eye(2)), 0))
