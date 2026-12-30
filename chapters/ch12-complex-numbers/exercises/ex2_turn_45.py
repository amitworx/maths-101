"""Exercise 2: eight turns of 45 degrees."""

import cmath
import math

turn = cmath.rect(1, math.radians(45))
print(f"Multiply by {turn:.4f}")

z = 4 + 0j
for step in range(1, 9):
    z *= turn  # the z in :z.2f below turns -0.00 into 0.00
    print(f"{step}: ({z.real:z.2f}, {z.imag:z.2f}), distance {abs(z):.2f}")
