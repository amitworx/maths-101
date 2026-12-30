"""Draw the tangent, with its gaps."""

import matplotlib.pyplot as plt
import numpy as np

degrees = np.linspace(-90, 270, 2000)
y = np.tan(np.radians(degrees))
y[abs(y) > 12] = np.nan  # leave the gaps open

plt.plot(degrees, y)
for gap in (-90, 90, 270):
    plt.axvline(gap, linestyle=":", color="gray")
plt.xticks(np.arange(-90, 271, 45))
plt.ylim(-8, 8)
plt.grid(alpha=0.4)
plt.xlabel("degrees")
plt.show()
