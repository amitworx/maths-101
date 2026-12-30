"""A sine wave with three mistakes."""

import matplotlib.pyplot as plt
import numpy as np

degrees = np.arange(0, 361, 30)
y = np.sin(3 * degrees)

plt.plot(degrees, y)
plt.grid(alpha=0.4)
plt.show()

print(round(3 * np.sin(30), 2))
