"""Exercise 4: five circles without a loop."""

import numpy as np

radii = np.array([1, 2, 3, 4, 5])
areas = np.pi * radii**2
print(areas.round(2))
print(f"The last is {areas[-1] / areas[0]:.0f} times the first.")
