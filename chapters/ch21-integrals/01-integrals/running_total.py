"""The running total of a cosine is a sine."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 4 * np.pi, 1000)
width = x[1] - x[0]
area_so_far = np.cumsum(np.cos(x)) * width

plt.plot(x, np.cos(x), label="cos(x)")
plt.fill_between(x, np.cos(x), alpha=0.2)
plt.plot(x, area_so_far, linewidth=5, alpha=0.5, label="area so far")
plt.plot(x, np.sin(x), "k--", linewidth=1, label="sin(x)")
plt.legend(loc="lower left")
plt.grid(alpha=0.4)
plt.show()
