"""Take a matrix apart and put it back together."""

import numpy as np

A = np.array([[3, 1, 1], [-1, 3, 1]])
U, s, Vt = np.linalg.svd(A, full_matrices=False)

print("shapes:", U.shape, s.shape, Vt.shape)
print("singular values:", s.round(4))
print((U @ np.diag(s) @ Vt).round(10))
