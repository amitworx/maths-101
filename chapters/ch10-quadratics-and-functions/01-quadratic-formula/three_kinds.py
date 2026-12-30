"""Parabolas with two roots, one root and none."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-1, 5, 200)
for c, style in [(1, "-"), (4, "--"), (6, ":")]:
    y = x**2 - 4 * x + c
    plt.plot(x, y, style, label=f"c = {c}, b² - 4ac = {16 - 4 * c}")

plt.axhline(0, color="black", linewidth=0.8)
plt.legend()
plt.grid(alpha=0.4)
plt.show()
