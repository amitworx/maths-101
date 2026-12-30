"""Multiplying complex numbers."""

import cmath
import math

z = 2 + 3j
w = 4 + 1j
product = z * w
print(product)

for number in (z, w, product):
    angle = math.degrees(cmath.phase(number))
    print(f"size {abs(number):.4f}, angle {angle:.2f}°")
print(f"{abs(z) * abs(w):.4f}")
