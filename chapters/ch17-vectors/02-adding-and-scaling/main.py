"""Add two vectors, tip to tail."""

import matplotlib.pyplot as plt
import numpy as np

a = np.array([4, 1])
b = np.array([1, 3])
total = a + b
print(total)

style = {"width": 0.05, "length_includes_head": True}
plt.arrow(0, 0, *a, color="tab:blue", label="a", **style)
plt.arrow(*a, *b, color="tab:orange", label="b", **style)
plt.arrow(0, 0, *total, color="tab:green", label="a + b", **style)
plt.axis("square")
plt.axis([-1, 6, -1, 6])
plt.grid(alpha=0.4)
plt.legend()
plt.show()
