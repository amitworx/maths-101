"""Exercise 4: cube roots by averaging."""


def cube_root(number, guess=1.0, steps=12):
    """Return the cube root, improving a guess step by step."""
    for _ in range(steps):
        guess = (2 * guess + number / guess**2) / 3
    return guess


print(round(cube_root(27), 10), round(cube_root(10), 6))
