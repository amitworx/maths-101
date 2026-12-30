"""The fifth roots of 1."""

import numpy as np

n = 5
roots = np.exp(2j * np.pi * np.arange(n) / n)

for z in roots:
    angle = np.degrees(np.angle(z)) % 360
    fifth_power = z**5
    print(f"{angle:5.0f}°: fifth power is {fifth_power.real:.4f}")
print("They add up to 0:", np.isclose(roots.sum(), 0))
