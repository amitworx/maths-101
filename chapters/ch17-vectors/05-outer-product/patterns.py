"""Pictures made from two lists."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 1, 300)
pairs = {
    "bell × bell": (np.exp(-20 * (t - 0.5) ** 2), np.exp(-60 * (t - 0.3) ** 2)),
    "wave × wave": (np.sin(20 * t), np.cos(35 * t)),
    "steps × ramp": (np.floor(6 * t), t),
}

plt.figure(figsize=(9, 3))
for place, (name, (a, b)) in enumerate(pairs.items(), start=1):
    plt.subplot(1, 3, place)
    plt.imshow(np.outer(a, b), cmap="cividis")
    plt.title(name)
    plt.axis("off")
plt.show()
