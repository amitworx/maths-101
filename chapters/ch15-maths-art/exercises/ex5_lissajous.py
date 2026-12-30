"""Exercise 5: Lissajous figures."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 1000)
plt.figure(figsize=(9, 3))
for place, (a, b) in enumerate([(3, 4), (1, 2), (5, 6)], start=1):
    plt.subplot(1, 3, place)
    plt.plot(np.sin(a * t), np.sin(b * t))
    plt.title(f"{b} loops along the side, {a} along the top", fontsize=8)
    plt.axis("equal")
    plt.axis("off")
plt.show()
