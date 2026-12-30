"""Exercise 1: five different dice."""

import math

import numpy as np

print(f"by counting:   {math.perm(6, 5) / 6**5:.4f}")

rng = np.random.default_rng(seed=1)
rolls = np.sort(rng.integers(1, 7, size=(500_000, 5)), axis=1)
different = np.all(np.diff(rolls, axis=1) > 0, axis=1)
print(f"by experiment: {different.mean():.4f}")
