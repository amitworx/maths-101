"""Waiting time against how busy the counter is."""

import matplotlib.pyplot as plt
import numpy as np


def mean_wait(between, service, rng, customers=60_000):
    """Return the mean waiting time in minutes."""
    gaps = rng.exponential(between, customers)
    needs = rng.exponential(service, customers)
    wait = total = 0
    for gap, need in zip(gaps[1:], needs[:-1], strict=True):
        wait = max(0, wait + need - gap)
        total += wait
    return total / customers


rng = np.random.default_rng(seed=11)
busy = np.array([0.3, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9])
measured = [mean_wait(5, 5 * b, rng) for b in busy]
smooth = np.linspace(0.05, 0.93, 200)

plt.plot(busy, measured, "o", label="simulation")
plt.plot(smooth, 5 * smooth**2 / (1 - smooth), label="theory")
plt.xlabel("share of the time that the counter is busy")
plt.ylabel("mean wait in minutes")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
