"""Convert between degrees and radians."""

import math

import numpy as np

print(math.radians(180))
print(f"{math.degrees(1):.2f}")

degrees = np.array([30, 45, 60, 90, 360])
for d, r in zip(degrees, np.radians(degrees), strict=True):
    print(f"{d:>3}° = {r:.4f} radians = {d / 180:.4g} × π")
