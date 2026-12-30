"""Toss a coin ten thousand times."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=22)
tosses = rng.integers(0, 2, size=10_000)  # 1 is heads, 0 is tails
number = np.arange(1, 10_001)
share = np.cumsum(tosses) / number

print("First ten tosses:", tosses[:10])
for n in (10, 100, 1000, 10_000):
    print(f"after {n:>6,} tosses: {share[n - 1]:.4f} heads")

plt.plot(number, share)
plt.axhline(0.5, linestyle="--", color="tab:red")
plt.xscale("log")
plt.ylim(0, 1)
plt.xlabel("number of tosses")
plt.ylabel("share of heads")
plt.grid(alpha=0.4)
plt.show()
