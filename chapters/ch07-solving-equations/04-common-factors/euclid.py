"""Euclid's way to find the gcd."""


def gcd(a, b):
    """Return the greatest common divisor, showing each step."""
    while b != 0:
        print(f"{a} = {a // b} × {b} + {a % b}")
        a, b = b, a % b
    return a


print("gcd:", gcd(252, 105))
