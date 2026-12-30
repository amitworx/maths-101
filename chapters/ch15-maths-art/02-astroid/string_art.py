"""The times table drawn on a circle."""

import matplotlib.pyplot as plt
import numpy as np

points = 200
n = np.arange(points)
circle = np.exp(2j * np.pi * n / points)

plt.figure(figsize=(10, 3.6))
for place, factor in enumerate([2, 3, 51], start=1):
    target = circle[(factor * n) % points]
    plt.subplot(1, 3, place)
    plt.plot(
        [circle.real, target.real], [circle.imag, target.imag], "teal", linewidth=0.5
    )
    plt.title(f"times {factor}")
    plt.axis("equal")
    plt.axis("off")
plt.show()
