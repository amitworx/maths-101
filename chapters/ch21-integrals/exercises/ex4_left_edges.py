"""Exercise 4: how the error shrinks."""

import numpy as np

for count in (10, 100, 1000):
    left = np.arange(count) / count
    area = np.sum(np.sqrt(left)) / count
    print(f"{count:>5} slices: {area:.5f}, error {2 / 3 - area:.5f}")
# Ten times as many slices, and the error is about ten times smaller.
