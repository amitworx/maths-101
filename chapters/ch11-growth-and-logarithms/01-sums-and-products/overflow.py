"""When a product gets too big for NumPy."""

import math

import numpy as np

print(np.prod(np.arange(1, 26)))
print(math.factorial(25))
print(np.prod(np.arange(1, 26), dtype=float))
