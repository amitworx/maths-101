"""Exercise 1: a five-pointed star in one line."""

import matplotlib.pyplot as plt

x = [0, 3, -5, 5, -3, 0]
y = [6, -4, 2.2, 2.2, -4, 6]
plt.plot(x, y, linewidth=3)
plt.axis("equal")
plt.axis("off")
plt.show()
