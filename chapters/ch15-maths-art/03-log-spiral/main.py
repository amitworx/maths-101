"""A spiral that adds and a spiral that multiplies."""

import matplotlib.pyplot as plt
import numpy as np

theta = np.linspace(0, 8 * np.pi, 2000)  # four turns
adding = theta
b = 0.12
multiplying = np.exp(b * theta)

plt.figure(figsize=(9, 4))
for place, (r, name) in enumerate([(adding, "adds"), (multiplying, "multiplies")], 1):
    plt.subplot(1, 2, place)
    plt.plot(r * np.cos(theta), r * np.sin(theta), linewidth=2.5, color="sienna")
    plt.title(name)
    plt.axis("equal")
    plt.axis("off")
plt.show()

print(f"Each turn is {np.exp(b * 2 * np.pi):.3f} times as far out as the last")
