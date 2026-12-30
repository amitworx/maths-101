"""The slope of a sine wave, step by step."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 4 * np.pi, 400)
y = np.sin(x)
slope = np.diff(y) / np.diff(x)
middle = (x[1:] + x[:-1]) / 2

plt.plot(x, y, label="sin(x)")
plt.plot(middle, slope, linewidth=5, alpha=0.4, label="its slope, measured")
plt.plot(x, np.cos(x), "--", color="black", linewidth=1, label="cos(x)")
plt.grid(alpha=0.4)
plt.legend(loc="lower right")
plt.show()

print("Largest difference from cos(x):", abs(slope - np.cos(middle)).max().round(4))
