"""Filled shapes from their corners."""

import matplotlib.pyplot as plt

kite_x = [0, 2, 0, -2]
kite_y = [3, 1, -3, 1]
plt.fill(kite_x, kite_y, color="tab:orange", alpha=0.6, edgecolor="black")

tail_x = [0, 0.7, -0.7]
tail_y = [-3, -4, -4]
plt.fill(tail_x, tail_y, color="tab:red", alpha=0.6, edgecolor="black")

plt.axis("equal")
plt.axis("off")
plt.show()
