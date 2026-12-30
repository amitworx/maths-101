"""Exercise 1: an archery target."""

import matplotlib.pyplot as plt
import numpy as np

angle = np.linspace(0, 2 * np.pi, 200)
colours = ["white", "black", "tab:blue", "tab:red", "gold"]
for radius, colour in zip([5, 4, 3, 2, 1], colours, strict=True):  # biggest first
    plt.fill(
        radius * np.cos(angle), radius * np.sin(angle), color=colour, edgecolor="black"
    )
plt.axis("equal")
plt.axis("off")
plt.show()
