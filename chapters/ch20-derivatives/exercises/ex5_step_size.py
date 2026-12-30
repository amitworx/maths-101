"""Exercise 5: steps that are too big."""

import numpy as np


def gradient(x, y):
    return np.array([-2 * x + y, -4 * y + x])


for step in (0.1, 0.45, 0.5):
    place = np.array([-2.5, 2.5])
    for _ in range(40):
        place = place + step * gradient(*place)
    print(f"step {step}: distance from the top {np.linalg.norm(place):.3g}")
# Big steps jump over the top and land further away on the other side.
