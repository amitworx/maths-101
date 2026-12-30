"""Check the string around an ellipse."""

import matplotlib.pyplot as plt
import numpy as np

a, b = 5, 3
c = np.sqrt(a**2 - b**2)
angle = np.linspace(0, 2 * np.pi, 200)
x, y = a * np.cos(angle), b * np.sin(angle)

string = np.hypot(x - c, y) + np.hypot(x + c, y)
print(f"Foci at ({c:.0f}, 0) and ({-c:.0f}, 0)")
print(f"Shortest string {string.min():.6f}, longest {string.max():.6f}")

plt.plot(x, y, linewidth=2)
plt.plot([-c, x[30], c], [0, y[30], 0], "o-", color="tab:orange", label="string")
plt.axis("equal")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
