"""Differences show how a sequence changes."""

import numpy as np

x = np.arange(8)
print("line:        ", np.diff(4 * x + 7))
print("squares:     ", np.diff(x**2))
print("and again:   ", np.diff(x**2, n=2))
print("powers of 2: ", np.diff(2**x))
