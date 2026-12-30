"""Two taxi fares as straight lines."""

import matplotlib.pyplot as plt
import numpy as np

km = np.linspace(0, 12, 50)
plt.plot(km, 18 * km + 50, label="18 per km + 50")
plt.plot(km, 25 * km + 20, "--", label="25 per km + 20")

plt.xlabel("Distance in km")
plt.ylabel("Fare in rupees")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
