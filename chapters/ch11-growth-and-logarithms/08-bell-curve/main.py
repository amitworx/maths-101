"""Find where a bell curve drops to half its height."""

import matplotlib.pyplot as plt
import numpy as np

s = 1.5
x = np.linspace(-6, 6, 12_001)
y = np.exp(-(x**2) / (2 * s**2))

right = x >= 0
nearest = np.argmin(abs(y[right] - 0.5))
half = x[right][nearest]
print(f"Searching: x = {half:.3f}")
print(f"Formula:   x = {s * np.sqrt(2 * np.log(2)):.3f}")

plt.plot(x, y)
plt.plot(
    [-half, half], [0.5, 0.5], "o--", label=f"width at half height: {2 * half:.2f}"
)
plt.grid(alpha=0.4)
plt.legend(loc="lower center")
plt.show()
