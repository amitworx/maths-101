"""A house drawn with one line."""

import matplotlib.pyplot as plt

x = [0, 4, 4, 2, 0, 0, 4, 0, 4]
y = [0, 0, 3, 5, 3, 0, 3, 3, 0]

plt.plot(x, y, linewidth=3)
plt.axis("equal")
plt.axis("off")
plt.show()
