"""Exercise 4: Euclid's method for 1071 and 462."""


def gcd(a, b):
    """Return the greatest common divisor, showing each step."""
    while b != 0:
        print(f"{a} = {a // b} × {b} + {a % b}")
        a, b = b, a % b
    return a


print("gcd:", gcd(1071, 462))
