"""What different correlations look like."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=5)
x = rng.normal(size=300)
noise = rng.normal(size=300)

plt.figure(figsize=(10, 2.8))
for place, r in enumerate([1, 0.8, 0, -0.95], start=1):
    y = r * x + np.sqrt(1 - r**2) * noise
    plt.subplot(1, 4, place)
    plt.plot(x, y, ".", markersize=3)
    plt.title(f"correlation {np.corrcoef(x, y)[0, 1]:.2f}")
    plt.axis("square")
    plt.axis([-3.5, 3.5, -3.5, 3.5])
plt.show()
