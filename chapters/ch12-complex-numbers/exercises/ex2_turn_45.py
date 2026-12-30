"""Exercise 2: eight turns of 45 degrees."""

import cmath
import math

turn = cmath.rect(1, math.radians(45))
print(f"Multiply by {turn:.4f}")

z = 4 + 0j
for step in range(1, 9):
    z *= turn
    print(f"{step}: ({z.real + 0:.2f}, {z.imag + 0:.2f}), distance {abs(z):.2f}")
