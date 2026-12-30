"""Exercise 2: a mandala of eight roses."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 2000)
plt.figure(figsize=(6, 6))
for n in range(8):
    size = 1 - n / 8
    r = size * (1 + 0.3 * np.cos(12 * t + n * np.pi))
    plt.fill(r * np.cos(t), r * np.sin(t), color=plt.cm.Spectral(n / 7))
plt.axis("equal")
plt.axis("off")
plt.show()
