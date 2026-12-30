"""Exercise 4: how many values does the pond visit?"""


def visited(r, settle=5000, count=200):
    """Return the different values after the pond has settled."""
    x = 0.2
    for _ in range(settle):
        x = r * x * (1 - x)
    values = set()
    for _ in range(count):
        x = r * x * (1 - x)
        values.add(round(x, 4))
    return values


for r in (3.2, 3.5, 3.55):
    print(f"r = {r}: {len(visited(r))} values")
