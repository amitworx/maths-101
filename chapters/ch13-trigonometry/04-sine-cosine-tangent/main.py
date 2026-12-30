"""Draw sine and cosine as waves."""

import matplotlib.pyplot as plt
import numpy as np

degrees = np.linspace(0, 720, 500)
angle = np.radians(degrees)

plt.plot(degrees, np.sin(angle), label="sine")
plt.plot(degrees, np.cos(angle), "--", label="cosine")
plt.xticks(np.arange(0, 721, 90))
plt.xlabel("degrees")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
