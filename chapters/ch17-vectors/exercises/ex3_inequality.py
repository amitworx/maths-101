"""Exercise 3: the dot product has a limit."""

import numpy as np

rng = np.random.default_rng(seed=3)
a = rng.normal(size=(1000, 4))
b = rng.normal(size=(1000, 4))
dots = abs((a * b).sum(axis=1))
limits = np.linalg.norm(a, axis=1) * np.linalg.norm(b, axis=1)
print("Always within the limit:", np.all(dots <= limits))

v = np.array([1, 2, 3])
print(
    "Equal when parallel:",
    np.isclose(v @ (5 * v), np.linalg.norm(v) * np.linalg.norm(5 * v)),
)
