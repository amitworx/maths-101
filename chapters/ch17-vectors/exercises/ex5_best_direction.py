"""Exercise 5: the best direction for cycling."""

import matplotlib.pyplot as plt
import numpy as np

wind = np.array([10, -2])
degrees = np.arange(360)
angle = np.radians(degrees)
helps = wind[0] * np.cos(angle) + wind[1] * np.sin(angle)

best = degrees[helps.argmax()]
print(f"Best direction {best}°, help {helps.max():.2f} km/h")
print(
    f"The wind itself: {np.degrees(np.arctan2(-2, 10)) % 360:.1f}°, {np.linalg.norm(wind):.2f} km/h"
)

plt.plot(degrees, helps)  # a cosine wave
plt.axhline(0, color="gray", linewidth=0.8)
plt.xlabel("direction in degrees")
plt.ylabel("help from the wind")
plt.show()
