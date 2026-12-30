"""Check the formula against the straight lines."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 400)

plt.figure(figsize=(5.5, 5.5))
for angle in np.linspace(0, 2 * np.pi, 61):
    plt.plot(
        [np.cos(angle), 0], [0, np.sin(angle)], color="lightsteelblue", linewidth=0.8
    )
plt.plot(np.cos(t) ** 3, np.sin(t) ** 3, color="crimson", linewidth=2.5)
plt.axis("equal")
plt.axis("off")
plt.show()

on_curve = abs(np.cos(t) ** 3) ** (2 / 3) + abs(np.sin(t) ** 3) ** (2 / 3)
print(on_curve.min().round(6), on_curve.max().round(6))
