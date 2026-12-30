"""Distances between points, in two and three dimensions."""

import math

import numpy as np

home = (2, 3)
shop = (10, 9)
print(math.dist(home, shop))

corner_a = np.array([0, 0, 0])
corner_b = np.array([4, 3, 2.5])  # a room of 4 m by 3 m, 2.5 m high
print(round(np.sqrt(np.sum((corner_b - corner_a) ** 2)), 3))
