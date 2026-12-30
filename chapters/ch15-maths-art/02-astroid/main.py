"""A star made only from straight lines."""

import matplotlib.pyplot as plt
import numpy as np

plt.figure(figsize=(5.5, 5.5))
for angle in np.linspace(0, 2 * np.pi, 121):
    plt.plot([np.cos(angle), 0], [0, np.sin(angle)], color="tab:blue", linewidth=0.6)

plt.axis("equal")
plt.axis("off")
plt.show()
