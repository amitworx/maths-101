"""Plot a rule as a set of points."""

import matplotlib.pyplot as plt
import numpy as np

x = np.arange(-5, 6)
y = x**2 - 10

plt.plot(x, y, "o")
plt.grid(alpha=0.4)
plt.xlabel("x")
plt.ylabel("x² - 10")
plt.show()
