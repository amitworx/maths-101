"""Pack seeds with three different angles."""

import matplotlib.pyplot as plt
import numpy as np

n = np.arange(600)
r = np.sqrt(n)  # keeps the seeds evenly spread
golden = 180 * (3 - np.sqrt(5))
print(f"The golden angle is {golden:.2f} degrees")

plt.figure(figsize=(10, 3.6))
for place, degrees in enumerate([90, 137, golden], start=1):
    angle = np.radians(degrees) * n
    plt.subplot(1, 3, place)
    plt.scatter(r * np.cos(angle), r * np.sin(angle), s=9, c=n, cmap="copper")
    plt.title(f"{degrees:.4g} degrees")
    plt.axis("equal")
    plt.axis("off")
plt.show()
