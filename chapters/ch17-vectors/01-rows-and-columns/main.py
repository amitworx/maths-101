"""Vectors as arrays."""

import numpy as np

walk = np.array([3, 4])
samosa = np.array([262, 5, 32, 13])  # calories, protein, carbohydrate, fat

print(walk, "has", len(walk), "numbers")
print(samosa.shape, samosa[1])
print("Length of the walk:", np.linalg.norm(walk))
