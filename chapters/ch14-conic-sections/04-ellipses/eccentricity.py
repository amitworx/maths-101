"""Ellipses from round to very thin."""

import matplotlib.pyplot as plt
import numpy as np

angle = np.linspace(0, 2 * np.pi, 300)
for e in (0, 0.5, 0.8, 0.95):
    b = np.sqrt(1 - e**2)  # with a = 1
    plt.plot(
        np.cos(angle), b * np.sin(angle), label=f"e = {e}, height {b:.0%} of width"
    )

plt.axis("equal")
plt.legend(loc="lower center", bbox_to_anchor=(0.5, -0.4))
plt.show()
