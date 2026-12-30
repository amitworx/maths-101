"""Contour lines of a round valley."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 300)
X, Y = np.meshgrid(x, x)
height = X**2 + Y**2

lines = plt.contour(X, Y, height, levels=[1, 4, 9, 16, 25])
plt.clabel(lines)
plt.axis("equal")
plt.grid(alpha=0.4)
plt.show()
