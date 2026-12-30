"""A graph with four mistakes in it."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-3, 3, 5)
plt.plot(x, x * 2, label="y = x²")
plt.plot([2, 4], "ro", label="(2, 4)")
plt.grid(alpha=0.4)
plt.show()
