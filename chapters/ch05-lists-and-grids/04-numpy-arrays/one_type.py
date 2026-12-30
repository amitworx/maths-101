"""Every item in an array has the same type."""

import numpy as np

whole = np.array([1, 2, 3])
whole[0] = 9.99
print(whole)

print(np.array([1, 2.5, 3]))
