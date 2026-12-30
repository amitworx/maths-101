"""Exercise 3: pi from random points."""

import numpy as np

rng = np.random.default_rng(seed=3)
for points in (100, 10_000, 1_000_000):
    x, y = rng.uniform(-1, 1, size=(2, points))
    print(f"{points:>9,} points: {4 * np.mean(x**2 + y**2 < 1):.4f}")
# The error shrinks with the square root, so 100 times the points give one more digit.
