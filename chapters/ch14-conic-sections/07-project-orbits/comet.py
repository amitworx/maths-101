"""Where is the comet at equal time steps?"""

import matplotlib.pyplot as plt
import numpy as np

a, e = 2.215, 0.848
M = np.linspace(0, 2 * np.pi, 41)  # forty equal steps of time

E = M.copy()
for _ in range(200):
    E = M + e * np.sin(E)  # use the last guess to make a better one
print("Largest error:", abs(E - e * np.sin(E) - M).max().round(9))

x = a * (np.cos(E) - e)
y = a * np.sqrt(1 - e**2) * np.sin(E)
plt.plot(x, y, "o-", linewidth=0.8, label="one dot every 30 days")
plt.plot(0, 0, "o", color="gold", markersize=12, markeredgecolor="black")
plt.axis("equal")
plt.legend(loc="upper left")
plt.show()

near = np.hypot(x, y) < 1
print(f"Nearer than the Earth for {near[:-1].mean():.0%} of the time")
