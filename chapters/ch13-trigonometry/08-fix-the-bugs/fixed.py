"""The sine wave, put right."""

import matplotlib.pyplot as plt
import numpy as np

degrees = np.linspace(0, 360, 200)
y = 3 * np.sin(np.radians(degrees))

plt.plot(degrees, y)
plt.grid(alpha=0.4)
plt.show()

print(round(3 * np.sin(np.radians(30)), 2))
