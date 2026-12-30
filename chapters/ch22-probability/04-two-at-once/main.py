"""Heights and weights together."""

import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(seed=6)
height = rng.normal(165, 7, 20_000)
weight = 62 + 0.8 * (height - 165) + rng.normal(0, 8, 20_000)

plt.figure(figsize=(9, 3.8))
plt.subplot(1, 2, 1)
plt.plot(height[:1500], weight[:1500], ".", markersize=3)
plt.xlabel("height in cm")
plt.ylabel("weight in kg")
plt.subplot(1, 2, 2)
plt.hist2d(height, weight, bins=45, cmap="magma")
plt.xlabel("height in cm")
plt.colorbar(label="people")
plt.show()

print(f"correlation: {np.corrcoef(height, weight)[0, 1]:.2f}")
tall = height > 175
print(f"mean weight of everybody: {weight.mean():.1f} kg")
print(f"mean weight above 175 cm: {weight[tall].mean():.1f} kg")
