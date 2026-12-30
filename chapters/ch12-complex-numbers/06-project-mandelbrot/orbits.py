"""Follow a few points through the rule."""


def follow(c, steps=6):
    """Return the size of z after each step of z -> z² + c."""
    z = 0
    sizes = []
    for _ in range(steps):
        z = z**2 + c
        sizes.append(round(abs(z), 2))
    return sizes


for c in (0.2, -1, 1j, 0.5, 1 + 1j):
    print(f"{c!s:>6}: {follow(c)}")
