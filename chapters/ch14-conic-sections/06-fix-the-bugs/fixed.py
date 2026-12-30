"""The two ellipses match."""

import matplotlib.pyplot as plt
import numpy as np

line = np.linspace(-5, 5, 300)
X, Y = np.meshgrid(line, line)
plt.contour(X, Y, X**2 / 16 + Y**2 / 4, levels=[1], linewidths=5)

angle = np.linspace(0, 2 * np.pi, 200)
plt.plot(4 * np.cos(angle), 2 * np.sin(angle), "--", color="tab:orange")
plt.axis("equal")
plt.show()
