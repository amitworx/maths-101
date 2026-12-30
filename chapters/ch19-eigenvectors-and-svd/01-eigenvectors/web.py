"""Rank five web pages by following links at random."""

import numpy as np

pages = ["Home", "News", "Shop", "Help", "Blog"]
links = {0: [1, 2, 3], 1: [0, 4], 2: [0], 3: [0, 2], 4: [0, 1]}

move = np.zeros((5, 5))
for start, targets in links.items():
    for target in targets:
        move[target, start] = 1 / len(targets)

visits = np.full(5, 1 / 5)
for _ in range(100):
    visits = 0.85 * move @ visits + 0.15 / 5  # sometimes jump to a random page

for i in np.argsort(-visits):
    print(f"{pages[i]:<5} {visits[i]:.3f}")
