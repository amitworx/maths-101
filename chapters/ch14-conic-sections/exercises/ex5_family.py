"""Exercise 5: one equation, several curves."""

import matplotlib.pyplot as plt
import numpy as np

line = np.linspace(-6, 6, 500)
X, Y = np.meshgrid(line, line)
names = {0: "circle", 1: "ellipse", 2: "two lines", 3: "hyperbola"}

plt.figure(figsize=(10, 2.8))
for place, (k, name) in enumerate(names.items(), start=1):
    plt.subplot(1, 4, place)
    plt.contour(X, Y, X**2 + k * X * Y + Y**2, levels=[4])
    plt.title(f"k = {k}: {name}")
    plt.axis("equal")
plt.show()
