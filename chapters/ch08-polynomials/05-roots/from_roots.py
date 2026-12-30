"""Make a polynomial with the roots you choose."""

import numpy as np

coefficients = np.poly([2, -1, 5])
print(coefficients)
print(np.polyval(coefficients, [2, -1, 5, 0]))
