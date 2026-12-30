"""Simulate a queue at a counter."""

import matplotlib.pyplot as plt
import numpy as np


def simulate(customers, between, service, rng):
    """Return the waiting time of each customer, in minutes."""
    arrive = np.cumsum(rng.exponential(between, customers))
    needs = rng.exponential(service, customers)
    waits = np.zeros(customers)
    free = 0  # the moment when the counter is next free
    for i in range(customers):
        start = max(arrive[i], free)
        waits[i] = start - arrive[i]
        free = start + needs[i]
    return waits


rng = np.random.default_rng(seed=100)
waits = simulate(200_000, between=5, service=4, rng=rng)
print(f"mean wait:      {waits.mean():.1f} minutes")
print(f"no wait at all: {np.mean(waits == 0):.0%}")
print(f"over 30 minutes: {np.mean(waits > 30):.0%}")

plt.hist(
    waits, bins=np.arange(0, 101, 2), density=True, edgecolor="white", linewidth=0.3
)
plt.xlabel("waiting time in minutes")
plt.ylabel("density")
plt.show()
