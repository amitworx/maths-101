"""Mark every peak and valley on a curve."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 10_001)
y = x * np.sin(x)

higher_than_left = y[1:-1] > y[:-2]
higher_than_right = y[1:-1] > y[2:]
peaks = np.flatnonzero(higher_than_left & higher_than_right) + 1
valleys = np.flatnonzero(~higher_than_left & ~higher_than_right) + 1

plt.plot(x, y)
plt.plot(x[peaks], y[peaks], "^", markersize=9, label="peaks")
plt.plot(x[valleys], y[valleys], "v", markersize=9, label="valleys")
plt.grid(alpha=0.4)
plt.legend()
plt.show()

print("Peaks:  ", x[peaks].round(2))
print("Valleys:", x[valleys].round(2))
