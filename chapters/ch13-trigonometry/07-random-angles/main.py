"""Different kinds of random numbers."""

import numpy as np

rng = np.random.default_rng(seed=13)

print(rng.random(4).round(3))
print(rng.integers(1, 7, size=10))
print(rng.normal(size=4).round(2))
print(rng.uniform(0, 360, size=3).round(0))
