"""A birthday experiment with mistakes."""

import numpy as np

rng = np.random.default_rng(seed=0)
matches = 0
for trial in range(2000):
    rng = np.random.default_rng(seed=0)
    birthdays = rng.integers(1, 365, size=23)
    if len(set(birthdays)) == 23:
        matches += 1
print(matches / trial)
