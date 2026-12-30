"""Exercise 2: should you switch doors?"""

import numpy as np

rng = np.random.default_rng(seed=2)
prize = rng.integers(0, 3, size=100_000)
choice = rng.integers(0, 3, size=100_000)

print(f"stay:   {np.mean(prize == choice):.1%}")
print(f"switch: {np.mean(prize != choice):.1%}")
# The host always removes an empty door. So if your first choice was wrong,
# which happens 2 times out of 3, switching takes you straight to the prize.
