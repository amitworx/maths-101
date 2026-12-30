"""Exercise 3: a curve with two gaps."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 2000)
bottom = x**2 - 4
bottom[abs(bottom) < 0.1] = np.nan
plt.plot(x, 1 / bottom)
plt.ylim(-3, 3)
plt.grid(alpha=0.4)
plt.show()
