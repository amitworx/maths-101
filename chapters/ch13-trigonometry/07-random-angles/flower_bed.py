"""Two ways to scatter points in a circle."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=7)
angle = rng.uniform(0, 2 * np.pi, 2000)
u = rng.random(2000)

plt.figure(figsize=(9, 4.5))
for place, (radius, title) in enumerate(
    [(u, "radius = u"), (np.sqrt(u), "radius = √u")], 1
):
    plt.subplot(1, 2, place)
    plt.plot(radius * np.cos(angle), radius * np.sin(angle), ".", markersize=3)
    plt.title(title)
    plt.axis("equal")
    plt.axis("off")
    print(f"{title}: {np.mean(radius < 0.5):.0%} in the inner half of the radius")
plt.show()
