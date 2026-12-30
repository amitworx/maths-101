"""A curve above its derivative."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-0.3, 4.4, 300)
f = x**3 - 6 * x**2 + 9 * x + 2
slope = 3 * x**2 - 12 * x + 9

plt.figure(figsize=(6, 6))
plt.subplot(2, 1, 1)
plt.plot(x, f)
plt.plot([1, 3], [6, 2], "o", color="tab:red")
plt.title("the curve")
plt.grid(alpha=0.4)

plt.subplot(2, 1, 2)
plt.plot(x, slope, color="tab:orange")
plt.fill_between(
    x, slope, where=slope > 0, alpha=0.3, color="tab:green", label="going up"
)
plt.fill_between(
    x, slope, where=slope < 0, alpha=0.3, color="tab:red", label="going down"
)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("its slope")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
