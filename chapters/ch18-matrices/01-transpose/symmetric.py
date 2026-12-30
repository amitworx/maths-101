"""A table of distances is symmetric."""

import numpy as np

towns = np.array([[0, 0], [30, 40], [60, 0]])
distances = np.array([[np.hypot(*(a - b)) for a in towns] for b in towns])
print(distances)
print(np.array_equal(distances, distances.T))
