"""Exercise 1: a famous sum."""

import numpy as np

n = np.arange(1, 1_000_001, dtype=float)
total = np.sum(1 / n**2)
print(f"{np.sqrt(6 * total):.5f}")  # it's pi!
