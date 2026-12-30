"""Exercise 2: a line and where it crosses the axes."""

import matplotlib.pyplot as plt
import numpy as np

slope = (-5 - 7) / (4 - -2)
intercept = 7 - slope * -2
crossing = -intercept / slope
print(f"y = {slope:g}x + {intercept:g}")
print(f"Crosses the axes at (0, {intercept:g}) and ({crossing:g}, 0)")

x = np.linspace(-4, 6, 2)
plt.plot(x, slope * x + intercept)
plt.plot([-2, 4], [7, -5], "o", label="given points")
plt.plot([0, crossing], [intercept, 0], "s", label="crossings")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
