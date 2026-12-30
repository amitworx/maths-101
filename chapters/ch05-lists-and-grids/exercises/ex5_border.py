"""Exercise 5: a grid with a border of ones."""

import numpy as np


def border(size):
    """Return a square grid with ones round the edge."""
    grid = np.zeros((size, size), dtype=int)
    grid[0] = 1
    grid[-1] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1
    return grid


print(border(5))
print(border(5).sum(), border(100).sum())
