"""Remainders of the times table as a picture."""

import matplotlib.pyplot as plt
import numpy as np

n = np.arange(41)
table = np.outer(n, n) % 20  # every number times every number

plt.imshow(table, cmap="magma")
plt.xlabel("first number")
plt.ylabel("second number")
plt.title("Remainder when the product is divided by 20")
plt.show()
