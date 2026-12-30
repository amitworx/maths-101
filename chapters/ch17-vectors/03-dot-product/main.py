"""A shopping bill is a dot product."""

import numpy as np

amounts = np.array([3, 2, 6])
prices = np.array([45, 60, 7])

print(amounts * prices)
print((amounts * prices).sum())
print(amounts @ prices)
