"""Exercise 4: one more link changes the ranking."""

import numpy as np


def rank(links):
    """Return the share of visits for each page."""
    move = np.zeros((5, 5))
    for start, targets in links.items():
        move[targets, start] = 1 / len(targets)
    visits = np.full(5, 1 / 5)
    for _ in range(100):
        visits = 0.85 * move @ visits + 0.15 / 5
    return visits


before = rank({0: [1, 2, 3], 1: [0, 4], 2: [0], 3: [0, 2], 4: [0, 1]})
after = rank({0: [1, 2, 3], 1: [0, 4], 2: [0], 3: [0, 2, 4], 4: [0, 1]})
for page, change in zip(
    ["Home", "News", "Shop", "Help", "Blog"], after - before, strict=True
):
    print(f"{page:<5} {change:+.3f}")
