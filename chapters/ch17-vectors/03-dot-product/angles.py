"""The angle between two vectors."""

import numpy as np


def angle_between(a, b):
    """Return the angle between two vectors in degrees."""
    cosine = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    return np.degrees(np.arccos(np.clip(cosine, -1, 1)))


east = np.array([1, 0])
for other in ([2, 2], [0, 5], [-3, 0], [4, 1]):
    b = np.array(other)
    print(f"{other}: dot product {east @ b:>2}, angle {angle_between(east, b):.1f}°")
