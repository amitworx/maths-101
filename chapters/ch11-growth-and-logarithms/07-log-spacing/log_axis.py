"""The same data on two different scales."""

import matplotlib.pyplot as plt
import numpy as np

days = np.arange(0, 25)
jar = 2.0**days
steady = 40_000 * days + 1

plt.figure(figsize=(9, 3.5))
for position, scale in [(1, "linear"), (2, "log")]:
    plt.subplot(1, 2, position)
    plt.plot(days, jar, label="doubling")
    plt.plot(days, steady, "--", label="adding")
    plt.yscale(scale)
    plt.title(f"{scale} scale")
    plt.xlabel("Day")
    plt.grid(alpha=0.4)
    plt.legend()
plt.show()
