"""Areas of some common shapes."""

import math


def rectangle_area(length, width):
    """Return the area of a rectangle."""
    return length * width


def triangle_area(base, height):
    """Return the area of a triangle: half of base times height."""
    return base * height / 2


def circle_area(radius):
    """Return the area of a circle: pi times the radius squared."""
    return math.pi * radius**2


print(rectangle_area(8, 5))
print(triangle_area(8, 5))
print(f"{circle_area(5):.2f}")
