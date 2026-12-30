"""Correlation is the cosine of an angle."""

import numpy as np

temperature = np.array([22, 25, 31, 28, 35, 38, 30])
ice_cream = np.array([40, 52, 80, 61, 98, 120, 70])
soup = np.array([65, 60, 31, 47, 20, 12, 38])
lottery = np.array([7, 41, 13, 28, 3, 36, 19])


def correlation(a, b):
    """Return the correlation, a number from -1 to 1."""
    a = a - a.mean()
    b = b - b.mean()
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


for name, data in [("ice cream", ice_cream), ("soup", soup), ("lottery", lottery)]:
    print(f"temperature and {name}: {correlation(temperature, data):.3f}")
print(np.corrcoef(temperature, ice_cream)[0, 1].round(3))
