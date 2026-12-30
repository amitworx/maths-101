"""Search for the best throwing angle."""

import numpy as np

GRAVITY = 9.81
degrees = np.linspace(1, 89, 881)
angles = np.radians(degrees)


def distance_thrown(speed, height):
    """Return how far a ball goes for every angle, from a starting height."""
    up = speed * np.sin(angles)
    along = speed * np.cos(angles)
    time = (up + np.sqrt(up**2 + 2 * GRAVITY * height)) / GRAVITY
    return along * time


for height in (0, 2, 20):
    distances = distance_thrown(20, height)
    best = distances.argmax()
    print(f"From {height} m up: {degrees[best]:.1f}° goes {distances[best]:.1f} m")
