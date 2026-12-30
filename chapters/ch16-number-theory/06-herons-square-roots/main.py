"""Find a square root by averaging."""

import math


def heron(number, guess, steps=5):
    """Improve a guess for the square root, showing each step."""
    for step in range(1, steps + 1):
        guess = (guess + number / guess) / 2
        print(f"step {step}: {guess:.12f}  error {abs(guess - math.sqrt(number)):.0e}")
    return guess


heron(10, guess=3, steps=3)
print()
result = heron(10, guess=1000, steps=13)
