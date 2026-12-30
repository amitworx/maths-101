"""Polygons and stars from roots of unity."""

import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(9, 3))
for place, (n, skip) in enumerate([(5, 1), (5, 2), (8, 3), (12, 5)], start=1):
    order = np.arange(n + 1) * skip  # which point to visit next
    z = np.exp(2j * np.pi * order / n)
    plt.subplot(1, 4, place)
    plt.plot(z.real, z.imag, linewidth=2)
    plt.title(f"{n} points, skip {skip}")
    plt.axis("equal")
    plt.axis("off")
plt.show()
