"""Build a table one simple layer at a time."""

import numpy as np

# Cups of tea sold: four shops in five weeks
sales = np.array(
    [
        [52, 61, 58, 70, 81],
        [25, 31, 28, 36, 40],
        [103, 119, 121, 138, 160],
        [49, 62, 60, 68, 82],
    ]
)
U, s, Vt = np.linalg.svd(sales, full_matrices=False)
print("singular values:", s.round(1))

layers = np.zeros(sales.shape)
for i in range(len(s)):
    layers = layers + s[i] * np.outer(U[:, i], Vt[i])
    print(f"with {i + 1} layers, the largest error is {abs(sales - layers).max():.1f}")
