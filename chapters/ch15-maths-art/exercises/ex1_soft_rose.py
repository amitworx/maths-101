"""Exercise 1: a rose that never reaches the centre."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 2000)
plt.figure(figsize=(8, 4))
for place, r in enumerate([1 + 0.5 * np.cos(8 * t), np.cos(8 * t)], start=1):
    plt.subplot(1, 2, place)
    plt.fill(
        r * np.cos(t), r * np.sin(t), color="hotpink", alpha=0.6, edgecolor="purple"
    )
    plt.axis("equal")
    plt.axis("off")
plt.show()
