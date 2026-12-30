"""The birthday experiment, put right."""

import numpy as np

rng = np.random.default_rng(seed=0)
trials = 20_000
matches = 0
for _ in range(trials):
    birthdays = rng.integers(1, 366, size=23)
    if len(set(birthdays)) < 23:
        matches += 1
print(f"experiment: {matches / trials:.3f}")

nobody = 1
for person in range(23):
    nobody *= (365 - person) / 365
print(f"exact:      {1 - nobody:.3f}")
