"""Exercise 5: one queue for two counters."""

import numpy as np


def mean_wait(counters, between, service, rng, customers=100_000):
    """Return the mean wait with one queue for several counters."""
    arrive = np.cumsum(rng.exponential(between, customers))
    needs = rng.exponential(service, customers)
    free = [0.0] * counters
    total = 0
    for a, need in zip(arrive, needs, strict=True):
        first = free.index(min(free))
        start = max(a, free[first])
        total += start - a
        free[first] = start + need
    return total / customers


rng = np.random.default_rng(seed=5)
print(f"one counter:  {mean_wait(1, 5, 4, rng):.0f} minutes")
print(f"two counters: {mean_wait(2, 2.5, 4, rng):.0f} minutes")
