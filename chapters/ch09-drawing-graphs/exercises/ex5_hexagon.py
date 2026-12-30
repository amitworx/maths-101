"""Exercise 5: a hexagon and its area."""

import math

import matplotlib.pyplot as plt

h = math.sqrt(3)
x = [2, 1, -1, -2, -1, 1]
y = [0, h, h, 0, -h, -h]

total = 0
for i in range(6):
    j = (i + 1) % 6
    total += x[i] * y[j] - x[j] * y[i]
print(f"Area: {abs(total) / 2:.4f}, and 6√3 = {6 * h:.4f}")

plt.fill(x, y, alpha=0.5, edgecolor="black")
plt.axis("equal")
plt.show()
