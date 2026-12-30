"""Fill the area under a curve with rectangles."""

import matplotlib.pyplot as plt
import numpy as np


def speed(t):
    """Speed of a car in metres per second, t seconds after the start."""
    return 0.3 * t * (10 - t)


t = np.linspace(0, 10, 300)
plt.figure(figsize=(10, 3))
for place, count in enumerate([5, 20, 100], start=1):
    width = 10 / count
    left = np.arange(count) * width
    heights = speed(left + width / 2)  # measure in the middle of each piece
    total = np.sum(heights * width)

    plt.subplot(1, 3, place)
    plt.bar(left, heights, width, align="edge", alpha=0.4, edgecolor="tab:blue")
    plt.plot(t, speed(t), color="tab:red")
    plt.title(f"{count} pieces: {total:.3f} m")
plt.show()
