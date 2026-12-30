"""Exercise 2: find the centre and radius of a circle."""

import matplotlib.pyplot as plt
import numpy as np

# x² - 6x = (x - 3)² - 9 and y² + 4y = (y + 2)² - 4
radius = np.sqrt(12 + 9 + 4)
print("Centre (3, -2), radius", radius)

line = np.linspace(-9, 9, 400)
X, Y = np.meshgrid(line, line)
plt.contour(X, Y, X**2 + Y**2 - 6 * X + 4 * Y - 12, levels=[0], linewidths=5)
angle = np.linspace(0, 2 * np.pi, 200)
plt.plot(
    3 + radius * np.cos(angle), -2 + radius * np.sin(angle), "--", color="tab:orange"
)
plt.axis("equal")
plt.show()
