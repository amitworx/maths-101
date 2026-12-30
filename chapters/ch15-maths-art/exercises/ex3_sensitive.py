"""Exercise 3: small changes to the sunflower's angle."""

import matplotlib.pyplot as plt
import numpy as np

n = np.arange(600)
plt.figure(figsize=(12, 2.8))
for place, degrees in enumerate(np.linspace(137.3, 137.7, 5), start=1):
    angle = np.radians(degrees) * n
    plt.subplot(1, 5, place)
    plt.scatter(np.sqrt(n) * np.cos(angle), np.sqrt(n) * np.sin(angle), s=4)
    plt.title(f"{degrees:.1f}°")
    plt.axis("equal")
    plt.axis("off")
plt.show()
