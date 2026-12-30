"""The same curve with few points and with many."""

import matplotlib.pyplot as plt
import numpy as np

for count, style in [(6, "o--"), (200, "-")]:
    x = np.linspace(-3, 3, count)
    plt.plot(x, x**3 - 4 * x, style, label=f"{count} points")

plt.grid(alpha=0.4)
plt.legend()
plt.show()
