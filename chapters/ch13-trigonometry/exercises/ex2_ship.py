"""Exercise 2: a ship's journey with complex numbers."""

import cmath
import math

position = 12 + cmath.rect(5, math.radians(30))
print(f"Distance {abs(position):.2f} km")
print(f"Direction {math.degrees(cmath.phase(position)):.1f}° north of east")
