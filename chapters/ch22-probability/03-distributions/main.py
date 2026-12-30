"""Four common distributions."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=4)
samples = {
    "uniform: a random moment\nin the hour": rng.uniform(0, 60, 50_000),
    "normal: heights": rng.normal(165, 7, 50_000),
    "binomial: heads\nin 20 tosses": rng.binomial(20, 0.5, 50_000),
    "exponential: minutes until\nthe next customer": rng.exponential(3, 50_000),
}

plt.figure(figsize=(9, 6))
for place, (name, data) in enumerate(samples.items(), start=1):
    whole = data.dtype == int
    bins = np.arange(data.max() + 2) - 0.5 if whole else 50
    plt.subplot(2, 2, place)
    plt.hist(data, bins=bins, density=True, edgecolor="white", linewidth=0.3)
    plt.title(name, fontsize=10)
plt.subplots_adjust(hspace=0.5)
plt.show()
