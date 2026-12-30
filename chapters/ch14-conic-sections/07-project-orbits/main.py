"""Draw the orbits of four planets and a comet."""

import matplotlib.pyplot as plt
import numpy as np

orbits = {  # name: (a in AU, eccentricity)
    "Mercury": (0.387, 0.206),
    "Venus": (0.723, 0.007),
    "Earth": (1.000, 0.017),
    "Mars": (1.524, 0.093),
    "Encke's comet": (2.215, 0.848),
}


def orbit(a, e):
    """Return the points of an orbit with the Sun at (0, 0)."""
    angle = np.linspace(0, 2 * np.pi, 400)
    b = a * np.sqrt(1 - e**2)
    return a * np.cos(angle) - a * e, b * np.sin(angle)


for name, (a, e) in orbits.items():
    plt.plot(*orbit(a, e), label=name)
    years = a**1.5
    print(f"{name:<14} {a * (1 - e):.2f} to {a * (1 + e):.2f} AU, {years:5.2f} years")

plt.plot(0, 0, "o", color="gold", markersize=10, markeredgecolor="black")
plt.axis("equal")
plt.legend(loc="lower left", fontsize=8)
plt.show()
