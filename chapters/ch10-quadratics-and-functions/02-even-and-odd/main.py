"""An even function and an odd function."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-2, 2, 200)

plt.figure(figsize=(9, 3.5))
plt.subplot(1, 2, 1)
plt.plot(x, x**4 - 3 * x**2)
plt.title("even: x⁴ - 3x²")
plt.grid(alpha=0.4)

plt.subplot(1, 2, 2)
plt.plot(x, x**3 - 2 * x, color="tab:orange")
plt.title("odd: x³ - 2x")
plt.grid(alpha=0.4)
plt.show()
