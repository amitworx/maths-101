"""Exercise 3: the columns of U."""

import numpy as np

rng = np.random.default_rng(seed=8)
U, s, Vt = np.linalg.svd(rng.normal(size=(5, 3)), full_matrices=False)
print(np.allclose(U.T @ U, np.eye(3)))
print(np.allclose(Vt @ Vt.T, np.eye(3)))
# Dot products of 0 and 1: the columns have length 1 and are at right angles.
