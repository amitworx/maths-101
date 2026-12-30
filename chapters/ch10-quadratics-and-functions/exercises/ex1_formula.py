"""Exercise 1: the quadratic formula by hand."""

import math

a, b, c = 3, -5, -2
inside = b**2 - 4 * a * c
print("Under the root:", inside)
print((-b - math.sqrt(inside)) / (2 * a), (-b + math.sqrt(inside)) / (2 * a))
