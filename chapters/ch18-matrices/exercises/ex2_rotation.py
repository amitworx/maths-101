"""Exercise 2: two turns make one."""

import numpy as np


def rotation(degrees):
    """Return the matrix that turns the plane anticlockwise."""
    angle = np.radians(degrees)
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])


print(np.allclose(rotation(30) @ rotation(60), rotation(90)))
print(np.allclose(rotation(25).T, np.linalg.inv(rotation(25))))  # a bonus fact
