"""An electricity bill in three pieces."""

import matplotlib.pyplot as plt
import numpy as np


def bill(units):
    """Return the cost of using some units of electricity."""
    return np.select(
        [units <= 100, units <= 300],
        [4 * units, 400 + 7 * (units - 100)],
        default=1800 + 9 * (units - 300),
    )


print(bill(np.array([50, 100, 101, 300, 400])))

units = np.linspace(0, 500, 501)
plt.plot(units, bill(units))
plt.plot([100, 300], bill(np.array([100, 300])), "o")
plt.xlabel("units used")
plt.ylabel("bill in rupees")
plt.grid(alpha=0.4)
plt.show()
