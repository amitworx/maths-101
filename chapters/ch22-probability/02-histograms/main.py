"""Sort numbers into bins and draw them."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=10)
minutes = 38 + rng.gamma(shape=5, scale=4, size=500)

counts, edges = np.histogram(minutes, bins=np.arange(35, 101, 5))
for count, left in zip(counts, edges[:-1], strict=True):
    print(f"{left:>3} to {left + 5:<3} {'█' * (count // 4)} {count}")

plt.figure(figsize=(10, 3))
for place, bins in enumerate([4, 20, 200], start=1):
    plt.subplot(1, 3, place)
    plt.hist(minutes, bins=bins, edgecolor="white", linewidth=0.5 if bins < 100 else 0)
    plt.title(f"{bins} bins")
    plt.xlabel("minutes")
plt.show()
