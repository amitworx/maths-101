"""Draw circles by walking around them."""

import matplotlib.pyplot as plt
import numpy as np


def circle(a, b, r):
    """Return the points of a circle with centre (a, b) and radius r."""
    angle = np.linspace(0, 2 * np.pi, 200)
    return a + r * np.cos(angle), b + r * np.sin(angle)


plt.plot(*circle(0, 0, 3), linewidth=3)
plt.plot(*circle(-1, 1, 0.4), linewidth=3)
plt.plot(*circle(1, 1, 0.4), linewidth=3)
plt.plot([-1.2, 0, 1.2], [-1, -1.6, -1], linewidth=3)
plt.axis("equal")
plt.axis("off")
plt.show()
