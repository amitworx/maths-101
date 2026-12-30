"""The quadratic formula for every quadratic."""

import cmath


def solve_quadratic(a, b, c):
    """Return both roots of ax² + bx + c = 0, which may be complex."""
    root = cmath.sqrt(b**2 - 4 * a * c)
    return (-b - root) / (2 * a), (-b + root) / (2 * a)


for a, b, c in [(1, -5, 6), (1, -4, 13), (2, 2, 5)]:
    first, second = solve_quadratic(a, b, c)
    print(first, second)
    print("   check:", a * first**2 + b * first + c, a * second**2 + b * second + c)
