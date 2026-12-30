"""An ellipse drawn in two ways that don't match."""

import matplotlib.pyplot as plt
import numpy as np

line = np.linspace(-3, 3, 300)
X, Y = np.meshgrid(line, line)
plt.contour(X, Y, X**2 / 16 + Y**2 / 4, levels=[0])

angle = np.linspace(0, 360, 200)
plt.plot(16 * np.cos(angle), 4 * np.sin(angle), "--")
plt.show()
