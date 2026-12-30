"""Parallel rays meet at the focus of a dish."""

import matplotlib.pyplot as plt
import numpy as np

p = 1.5  # height of the focus
x = np.linspace(-4, 4, 200)
plt.plot(x, x**2 / (4 * p), color="black", linewidth=3)

for start in np.linspace(-3.5, 3.5, 8):
    height = start**2 / (4 * p)
    plt.plot([start, start], [5, height], color="tab:orange", linewidth=1)
    plt.plot([start, 0], [height, p], color="tab:orange", linewidth=1)

plt.plot(0, p, "o", color="tab:red", markersize=10, label="focus")
plt.axis("equal")
plt.axis("off")
plt.legend(loc="upper right")
plt.show()
