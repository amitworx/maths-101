"""Every number times every number."""

import numpy as np

hours = np.array([1, 2, 5, 8])
rates = np.array([150, 200, 400])

print(np.outer(hours, rates))
