"""Draw throws at different angles."""

import math

import matplotlib.pyplot as plt
import numpy as np

GRAVITY = 9.81


def coefficients(speed, degrees):
    """Return a and b, so that the height is y = ax² + bx."""
    angle = math.radians(degrees)
    a = -GRAVITY / (2 * speed**2 * math.cos(angle) ** 2)
    b = math.tan(angle)
    return a, b


for degrees in (15, 30, 45, 60, 75):
    a, b = coefficients(20, degrees)
    distance = -b / a  # the root that isn't zero
    top = -(b**2) / (4 * a)  # the height in the middle
    x = np.linspace(0, distance, 100)
    plt.plot(x, a * x**2 + b * x, label=f"{degrees}°")
    print(f"{degrees}°: {distance:.1f} m far, {top:.1f} m high")

plt.xlabel("metres")
plt.ylabel("height in metres")
plt.axis("equal")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
