"""A grid of points from two lists."""

import numpy as np

x = np.array([0, 1, 2, 3])
y = np.array([0, 10, 20])
X, Y = np.meshgrid(x, y)

print(X)
print(Y)
print(X + Y)
