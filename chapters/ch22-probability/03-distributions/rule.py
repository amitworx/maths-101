"""How much lies within 1, 2 and 3 standard deviations?"""

import numpy as np

rng = np.random.default_rng(seed=5)
data = rng.normal(100, 15, size=1_000_000)
for k in (1, 2, 3):
    inside = np.mean(abs(data - 100) < k * 15)
    print(f"standard deviations: {k}, share inside: {inside:.1%}")
