"""A curve with a gap in it."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-4, 8, 1000)
y = (x + 1) / (x - 2)
y[abs(x - 2) < 0.05] = np.nan  # leave a gap near x = 2

plt.plot(x, y)
plt.axvline(2, linestyle=":", color="gray")
plt.axhline(1, linestyle=":", color="gray")
plt.ylim(-10, 10)
plt.grid(alpha=0.4)
plt.title("y = (x + 1) / (x - 2)")
plt.show()
