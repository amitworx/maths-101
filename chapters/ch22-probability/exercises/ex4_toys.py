"""Exercise 4: collect all six toys."""

import numpy as np

rng = np.random.default_rng(seed=4)
boxes_needed = []
for _ in range(20_000):
    toys = set()
    boxes = 0
    while len(toys) < 6:
        toys.add(int(rng.integers(6)))
        boxes += 1
    boxes_needed.append(boxes)
print(f"experiment: {np.mean(boxes_needed):.1f} boxes")
print(f"exact:      {sum(6 / k for k in range(1, 7)):.1f} boxes")
