"""Areas under a density are probabilities."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=3)
heights = rng.normal(165, 7, size=20_000)  # in cm

x = np.linspace(135, 195, 601)
curve = np.exp(-(((x - 165) / 7) ** 2) / 2) / (7 * np.sqrt(2 * np.pi))
part = (x >= 160) & (x <= 175)

plt.hist(heights, bins=60, density=True, alpha=0.4)
plt.plot(x, curve, color="tab:red")
plt.fill_between(x[part], curve[part], alpha=0.4, color="tab:red")
plt.xlabel("height in cm")
plt.show()

print("whole area:", np.trapezoid(curve, x).round(4))
print("from 160 to 175, by area:    ", np.trapezoid(curve[part], x[part]).round(3))
print(
    "from 160 to 175, by counting:",
    np.mean((heights >= 160) & (heights <= 175)).round(3),
)
