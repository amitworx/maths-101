"""Exercise 2: the angles of a triangle."""

import numpy as np

corners = [np.array(p) for p in [(0, 0), (6, 0), (2, 5)]]
angles = []
for i in range(3):
    here, first, second = corners[i], corners[(i + 1) % 3], corners[(i + 2) % 3]
    a, b = first - here, second - here
    cosine = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    angles.append(np.degrees(np.arccos(cosine)))
print([f"{angle:.2f}" for angle in angles])
print(f"Sum: {sum(angles):.2f}")
