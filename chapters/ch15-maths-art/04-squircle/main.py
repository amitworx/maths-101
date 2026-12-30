"""Shapes between a star, a circle and a square."""

import matplotlib.pyplot as plt
import numpy as np

line = np.linspace(-1.2, 1.2, 600)
X, Y = np.meshgrid(line, line)
powers = [2 / 3, 1, 2, 4, 20]
colours = plt.cm.viridis(np.linspace(0, 0.9, len(powers)))

for p, colour in zip(powers, colours, strict=True):
    shape = abs(X) ** p + abs(Y) ** p
    plt.contour(X, Y, shape, levels=[1], colors=[colour], linewidths=2)
    plt.plot([], [], color=colour, label=f"p = {p:.3g}")  # only for the legend

plt.axis("square")
plt.legend(loc="center")
plt.show()
