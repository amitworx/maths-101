"""The last digits in some rows of the times table."""

import numpy as np

steps = np.arange(1, 11)
for n in (2, 3, 5, 7, 9):
    print(n, (n * steps) % 10)
