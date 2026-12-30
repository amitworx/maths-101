"""Find a sound from the moments when three people hear it."""

import matplotlib.pyplot as plt
import numpy as np

SPEED = 0.34  # km per second
friends = {"Asha": (0, 0), "Bilal": (6, 0), "Chen": (1, 5)}
heard = {"Asha": 0.0, "Bilal": 9.0, "Chen": 3.5}  # seconds after Asha

line = np.linspace(-3, 9, 1201)
X, Y = np.meshgrid(line, line)
distance = {name: np.hypot(X - x, Y - y) for name, (x, y) in friends.items()}

error = 0
for name in ("Bilal", "Chen"):
    difference = distance[name] - distance["Asha"] - SPEED * heard[name]
    plt.contour(X, Y, difference, levels=[0])
    error = error + difference**2

row, column = np.unravel_index(error.argmin(), error.shape)
print(f"The lightning struck near ({line[column]:.2f}, {line[row]:.2f}) km")

for name, (x, y) in friends.items():
    plt.plot(x, y, "o")
    plt.text(x + 0.15, y + 0.15, name)
plt.plot(line[column], line[row], "r*", markersize=16)
plt.axis("equal")
plt.show()
