"""Averages of dice turn into a bell."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=30)
plt.figure(figsize=(11, 2.8))
for place, dice in enumerate([1, 2, 5, 30], start=1):
    means = rng.integers(1, 7, size=(100_000, dice)).mean(axis=1)
    step = 1 / dice
    bins = np.arange(1 - step / 2, 6 + step, step)
    plt.subplot(1, 4, place)
    plt.hist(means, bins=bins, density=True)
    plt.xlim(0.5, 6.5)
    plt.title(f"{dice} dice" if dice > 1 else "1 die")
    print(f"dice: {dice:>2}, mean {means.mean():.2f}, spread {means.std():.3f}")
plt.show()
