"""Exercise 4: three stars side by side."""

import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(9, 3))
for place, (n, skip) in enumerate([(5, 2), (7, 3), (9, 4)], start=1):
    z = np.exp(2j * np.pi * np.arange(n + 1) * skip / n)
    plt.subplot(1, 3, place)
    plt.fill(z.real, z.imag, alpha=0.3)
    plt.plot(z.real, z.imag)
    plt.axis("equal")
    plt.axis("off")
plt.show()
