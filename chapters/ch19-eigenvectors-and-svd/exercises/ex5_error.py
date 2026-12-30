"""Exercise 5: the error against the number of layers."""

import matplotlib.pyplot as plt
import numpy as np

y, x = np.mgrid[0:150, 0:200] / 200
picture = 0.5 + 0.4 * np.sin(12 * x) * np.cos(9 * y)
picture[np.hypot(x - 0.5, y - 0.35) < 0.15] = 1  # your own photo could go here

U, s, Vt = np.linalg.svd(picture, full_matrices=False)
layers = range(1, 61)
errors = [np.linalg.norm(picture - U[:, :k] @ np.diag(s[:k]) @ Vt[:k]) for k in layers]
plt.plot(layers, errors, "o-", markersize=3)
plt.xlabel("layers")
plt.ylabel("error")
plt.grid(alpha=0.4)
plt.show()
