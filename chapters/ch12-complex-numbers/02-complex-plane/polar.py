"""Size and direction of a complex number."""

import cmath
import math

z = 3 + 4j
size = abs(z)
angle = cmath.phase(z)

print(size)
print(f"{math.degrees(angle):.2f} degrees")

back = cmath.rect(size, angle)
print(f"{back:.1f}")
