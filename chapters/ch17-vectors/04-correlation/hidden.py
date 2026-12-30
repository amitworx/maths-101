"""A perfect connection with no correlation."""

import numpy as np

x = np.linspace(-1, 1, 201)
y = x**2
print(abs(np.corrcoef(x, y)[0, 1]) < 1e-10)
