"""Read the diagonal of a matrix."""

import numpy as np

sales = np.array([[5, 2, 0], [1, 7, 3], [4, 0, 6]])
print(np.diag(sales), np.trace(sales))

rng = np.random.default_rng(seed=1)
print(rng.integers(0, 10, size=(2, 4)))
