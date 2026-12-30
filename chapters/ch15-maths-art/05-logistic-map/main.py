"""Fish in a pond with different growth rates."""


def follow(r, x=0.2, years=1000, show=6):
    """Return the last few values after many years."""
    values = []
    for _ in range(years):
        x = r * x * (1 - x)
        values.append(round(x, 3) + 0.0)
    return values[-show:]


for r in (0.9, 2.5, 3.2, 3.5, 3.83):
    print(f"r = {r}: {follow(r)}")
