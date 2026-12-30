"""A hyperbola with its asymptotes and foci."""

import matplotlib.pyplot as plt
import numpy as np

a, b = 2, 1.5
c = np.sqrt(a**2 + b**2)  # a plus sign this time

line = np.linspace(-7, 7, 600)
X, Y = np.meshgrid(line, line)
plt.contour(X, Y, X**2 / a**2 - Y**2 / b**2, levels=[1], colors="tab:blue")
plt.plot(line, b / a * line, ":", color="gray")
plt.plot(line, -b / a * line, ":", color="gray")
plt.plot([-c, c], [0, 0], "o", color="tab:orange", label="foci")
plt.axis("equal")
plt.grid(alpha=0.4)
plt.legend()
plt.show()

y = np.array([0, 1, 5])
x = a * np.sqrt(1 + y**2 / b**2)
print((np.hypot(x + c, y) - np.hypot(x - c, y)).round(6))
