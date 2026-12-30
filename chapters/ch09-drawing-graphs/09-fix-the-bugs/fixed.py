"""The same graph, put right."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-3, 3, 200)
plt.plot(x, x**2, label="y = x²")
plt.plot(2, 4, "ro", label="(2, 4)")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
