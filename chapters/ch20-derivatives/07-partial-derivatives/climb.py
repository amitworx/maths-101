"""Climb a hill by following the gradient."""

import matplotlib.pyplot as plt
import numpy as np


def height(x, y):
    return 9 - x**2 - 2 * y**2 + x * y


def gradient(x, y):
    return np.array([-2 * x + y, -4 * y + x])


line = np.linspace(-3, 3, 200)
X, Y = np.meshgrid(line, line)
plt.contourf(X, Y, height(X, Y), levels=20, cmap="terrain")
plt.colorbar(label="height")

for start in ([-2.5, 2.5], [2.7, -1.0]):
    path = [np.array(start)]
    for _ in range(40):
        path.append(path[-1] + 0.1 * gradient(*path[-1]))
    path = np.array(path)
    plt.plot(path[:, 0], path[:, 1], "o-", color="black", markersize=3)
    print(f"from {start} to ({path[-1][0]:z.2f}, {path[-1][1]:z.2f})")  # z: no -0.00

plt.axis("equal")
plt.show()
