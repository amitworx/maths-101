"""Matrix multiplication written out in full."""

import numpy as np


def multiply(A, B):
    """Multiply two matrices with plain loops."""
    rows, middle = A.shape
    middle_b, columns = B.shape
    if middle != middle_b:
        raise ValueError(f"{A.shape} and {B.shape} don't fit together")
    result = np.zeros((rows, columns))
    for i in range(rows):
        for j in range(columns):
            result[i, j] = A[i, :] @ B[:, j]
    return result


rng = np.random.default_rng(seed=0)
A = rng.integers(0, 5, size=(2, 3))
B = rng.integers(0, 5, size=(3, 4))
print(multiply(A, B))
print(np.array_equal(multiply(A, B), A @ B))
