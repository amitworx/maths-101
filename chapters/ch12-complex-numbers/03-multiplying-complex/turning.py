"""Turn a shape by multiplying."""

import cmath
import math

import matplotlib.pyplot as plt
import numpy as np

flag = np.array([0, 3, 3 + 1j, 2 + 1j, 2, 0])

for degrees in (0, 40, 90, 200):
    turned = flag * cmath.rect(1, math.radians(degrees))
    plt.plot(turned.real, turned.imag, linewidth=3, label=f"{degrees}°")

plt.axis("equal")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
