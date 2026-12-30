"""Checking a rule with many random values."""

import random


def average(a, b):
    """Return the number halfway between a and b."""
    return (a + b) / 2


for _ in range(1000):
    a = random.randint(-500, 500)
    b = random.randint(-500, 500)
    assert average(a, b) == average(b, a)
    assert min(a, b) <= average(a, b) <= max(a, b)

print("1,000 random pairs checked.")
