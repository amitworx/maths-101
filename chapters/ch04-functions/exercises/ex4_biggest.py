"""Exercise 4: the biggest of three numbers."""

import random


def biggest_of_three(a, b, c):
    """Return the largest of the three numbers."""
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest


for _ in range(1000):
    a = random.randint(-50, 50)
    b = random.randint(-50, 50)
    c = random.randint(-50, 50)
    assert biggest_of_three(a, b, c) == max(a, b, c)
print("Same answer as max every time.")
