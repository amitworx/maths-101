"""Make a poster of nine random designs."""

import matplotlib.pyplot as plt
import numpy as np


def design(rng):
    """Return the points of one random closed curve."""
    t = np.linspace(0, 2 * np.pi, 3000)
    curve = np.exp(1j * t)
    symmetry = rng.integers(3, 9)
    for _ in range(3):
        speed = 1 + symmetry * rng.integers(-4, 5)
        curve = curve + rng.uniform(0.2, 0.7) * np.exp(1j * speed * t)
    return curve / abs(curve).max()


rng = np.random.default_rng(seed=2027)
figure = plt.figure(figsize=(7, 7.6), facecolor="#fbf6ea")
for place in range(1, 10):
    curve = design(rng)
    colour = plt.cm.twilight_shifted(rng.uniform(0.1, 0.9))
    plt.subplot(3, 3, place)
    plt.fill(curve.real, curve.imag, color=colour, alpha=0.35)
    plt.plot(curve.real, curve.imag, color=colour, linewidth=1)
    plt.axis("equal")
    plt.axis("off")

plt.suptitle("nine turns of the wheel", fontsize=18, family="serif")
plt.show()
