"""Colour the space under a curve."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 6, 200)
y = 0.5 * x * (6 - x)

plt.plot(x, y)
plt.fill_between(x, y, alpha=0.3)
plt.grid(alpha=0.4)
plt.show()
