"""Exercise 1: a plane in the wind."""

import numpy as np

plane = np.array([0, 800])
wind = np.array([90, 0])
ground = plane + wind
print(f"{np.linalg.norm(ground):.1f} km/h over the ground")
print(f"{np.degrees(np.arctan2(ground[0], ground[1])):.1f}° off course")
