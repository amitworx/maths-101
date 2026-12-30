"""Sine and cosine on the unit circle."""

import matplotlib.pyplot as plt
import numpy as np

theta = np.linspace(0, 2 * np.pi, 300)
angle = np.radians(50)
x, y = np.cos(angle), np.sin(angle)

plt.plot(np.cos(theta), np.sin(theta), color="gray")
plt.plot([0, x], [0, y], color="black")
plt.plot([0, x], [0, 0], linewidth=4, label=f"cosine = {x:.2f}")
plt.plot([x, x], [0, y], linewidth=4, label=f"sine = {y:.2f}")
plt.plot(x, y, "ko")
plt.text(0.13, 0.04, "50°", fontsize=12)

plt.axis("equal")
plt.grid(alpha=0.4)
plt.legend(loc="lower left")
plt.show()
