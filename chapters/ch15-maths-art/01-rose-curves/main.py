"""Draw a rose with a wave wrapped around a circle."""

import matplotlib.pyplot as plt
import numpy as np

theta = np.linspace(0, 2 * np.pi, 1000)

plt.figure(figsize=(10, 2.8))
for place, k in enumerate([2, 3, 4, 5, 7], start=1):
    r = np.cos(k * theta)
    plt.subplot(1, 5, place)
    plt.plot(r * np.cos(theta), r * np.sin(theta), color="crimson")
    plt.title(f"k = {k}")
    plt.axis("equal")
    plt.axis("off")
plt.show()
