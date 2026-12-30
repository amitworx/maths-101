"""Roses with fractions in them."""

import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(9, 3.2))
for place, (top, bottom) in enumerate([(2, 3), (5, 4), (8, 5), (7, 9)], start=1):
    theta = np.linspace(0, 2 * np.pi * bottom, 4000)  # go round several times
    r = np.cos(top / bottom * theta)
    plt.subplot(1, 4, place)
    plt.plot(r * np.cos(theta), r * np.sin(theta), color="purple", linewidth=1)
    plt.title(f"k = {top}/{bottom}")
    plt.axis("equal")
    plt.axis("off")
plt.show()
