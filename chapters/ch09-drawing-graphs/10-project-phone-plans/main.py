"""Compare three phone plans in one picture."""

import matplotlib.pyplot as plt
import numpy as np


def basic(gb):
    return 25 * gb


def plus(gb):
    return 180 + 7 * gb


def unlimited(gb):
    return 399 + 0 * gb


gb = np.linspace(0, 40, 401)
costs = np.array([basic(gb), plus(gb), unlimited(gb)])
cheapest = costs.min(axis=0)

for cost, name, style in zip(
    costs, ["Basic", "Plus", "Max"], ["-", "--", "-."], strict=True
):
    plt.plot(gb, cost, style, label=name)
plt.fill_between(gb, cheapest, alpha=0.2, color="gray", label="cheapest")

plt.xlabel("Data in GB")
plt.ylabel("Rupees a month")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
