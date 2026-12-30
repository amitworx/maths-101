"""A grid of numbers as a picture."""

import matplotlib.pyplot as plt
import numpy as np

grid = np.array(
    [
        [0, 0, 1, 1, 0, 0],
        [0, 1, 2, 2, 1, 0],
        [1, 2, 4, 4, 2, 1],
        [0, 1, 2, 2, 1, 0],
        [0, 0, 1, 1, 0, 0],
    ]
)

plt.imshow(grid, cmap="viridis")
plt.colorbar(label="value")
for (row, column), value in np.ndenumerate(grid):
    colour = "white" if value < 4 else "black"
    plt.text(column, row, value, ha="center", va="center", color=colour)
plt.show()
