"""Exercise 4: distance from the diagonal."""

import matplotlib.pyplot as plt
import numpy as np

n = np.arange(20)
grid = abs(n.reshape(20, 1) - n)  # reshape stands the numbers up as a column
print(grid[3, 11], grid[11, 3], grid.max())
plt.imshow(grid)
plt.colorbar()
plt.show()
