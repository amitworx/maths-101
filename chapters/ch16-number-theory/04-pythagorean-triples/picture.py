"""All triples with short sides up to 2000."""

import matplotlib.pyplot as plt
import numpy as np

side = np.arange(1, 2001)
A, B = np.meshgrid(side, side)
C = np.sqrt(A**2 + B**2)
whole = np.round(C) ** 2 == A**2 + B**2

plt.figure(figsize=(6, 6))
plt.plot(A[whole], B[whole], ".", markersize=2, color="darkgreen")
plt.axis("square")
plt.xlabel("a")
plt.ylabel("b")
plt.show()
print(whole.sum(), "points")
