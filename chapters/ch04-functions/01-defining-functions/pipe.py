"""Functions built from other functions."""

import math


def circle_area(radius):
    """Return the area of a circle."""
    return math.pi * radius**2


def ring_area(outer, inner):
    """Return the area between two circles with the same centre."""
    return circle_area(outer) - circle_area(inner)


print(f"{ring_area(5, 4):.2f}")
print(f"{ring_area(5, 0):.2f}")
