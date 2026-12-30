"""Which arrows keep their direction?"""

import matplotlib.pyplot as plt
import numpy as np

A = np.array([[2, 1], [1, 2]])

for degrees in range(0, 360, 15):
    angle = np.radians(degrees)
    v = np.array([np.cos(angle), np.sin(angle)])
    w = A @ v
    cross = v[0] * w[1] - v[1] * w[0]  # zero if v and w are on the same line
    colour = "tab:red" if np.isclose(cross, 0) else "lightgray"
    plt.plot([0, w[0]], [0, w[1]], color=colour, linewidth=1.5, zorder=2)
    plt.plot([0, v[0]], [0, v[1]], color="skyblue", linewidth=5, zorder=1)

plt.axis("equal")
plt.grid(alpha=0.4)
plt.title("blue: before, gray and red: after")
plt.show()
