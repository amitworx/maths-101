"""Two ways to make evenly spaced numbers."""

import numpy as np

print(np.arange(0, 1, 0.25))  # you choose the step
print(np.linspace(0, 1, 5))  # you choose how many
print(np.zeros(4), np.ones(3))
