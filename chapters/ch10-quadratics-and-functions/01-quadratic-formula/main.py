"""Solve any quadratic."""

import math


def solve_quadratic(a, b, c):
    """Return the real roots of ax² + bx + c = 0 as a list."""
    inside = b**2 - 4 * a * c
    middle = -b / (2 * a)
    if inside < 0:
        return []
    if inside == 0:
        return [middle]
    distance = math.sqrt(inside) / (2 * abs(a))
    return [middle - distance, middle + distance]


print(solve_quadratic(1, 3, -5))
print(solve_quadratic(1, -6, 9))
print(solve_quadratic(1, 2, 5))
