"""Exercise 2: seats in a theatre."""

import numpy as np

rows = np.arange(30)
print("NumPy:  ", np.sum(20 + 2 * rows))
first, last = 20, 20 + 2 * 29
print("Formula:", 30 * (first + last) // 2)
