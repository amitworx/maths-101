"""When is the water deep enough?"""

import matplotlib.pyplot as plt
import numpy as np

hours = np.linspace(0, 24, 1441)  # one point a minute
depth = 5 + 1.8 * np.cos(2 * np.pi * hours / 12.4)

deep = depth >= 6
changes = hours[1:][deep[1:] != deep[:-1]]
print("The depth passes 6 m at", changes.round(1), "hours")

plt.plot(hours, depth)
plt.fill_between(hours, 0, depth, where=deep, alpha=0.3, label="deep enough")
plt.axhline(6, linestyle=":", color="gray")
plt.xlabel("hours after high tide")
plt.ylabel("depth in metres")
plt.legend(loc="lower right")
plt.show()
