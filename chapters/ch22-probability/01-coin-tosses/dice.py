"""Count outcomes, then check with an experiment."""

import numpy as np

wanted = [(a, b) for a in range(1, 7) for b in range(1, 7) if a + b == 7]
print(wanted)
print(f"by counting:   {len(wanted) / 36:.4f}")

rng = np.random.default_rng(seed=7)
sums = rng.integers(1, 7, size=(1_000_000, 2)).sum(axis=1)
print(f"by experiment: {np.mean(sums == 7):.4f}")
