"""Sums and products of many numbers."""

import numpy as np

n = np.arange(1, 6)
print(np.sum(n**2))
print(np.prod(n))
print(np.cumsum(n))
print(np.cumprod(n))
