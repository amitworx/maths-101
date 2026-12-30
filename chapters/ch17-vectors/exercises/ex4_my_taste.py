"""Exercise 4: compare your own taste with two others."""

import numpy as np

me = np.array([2, 1, 4, 0, 0, 5])  # change these to your own ratings
others = {"Arjun": np.array([4, 5, 2, 1, 5, 1]), "Fatima": np.array([1, 2, 5, 4, 1, 5])}

for name, ratings in others.items():
    both = (me > 0) & (ratings > 0)
    a, b = me[both] - 3, ratings[both] - 3
    print(f"{name}: {a @ b / (np.linalg.norm(a) * np.linalg.norm(b)):.2f}")
