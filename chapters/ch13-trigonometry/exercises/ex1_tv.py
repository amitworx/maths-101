"""Exercise 1: the size of a television."""

import math

diagonal = 55 * 2.54
unit = diagonal / math.hypot(16, 9)
print(f"{16 * unit:.1f} cm wide and {9 * unit:.1f} cm high")
