"""Send a shape through several matrices."""

import matplotlib.pyplot as plt
import numpy as np

letter_f = np.array(
    [[0, 0, 2, 2, 1, 1, 1.7, 1.7, 1, 1], [0, 4, 4, 3, 3, 2.4, 2.4, 1.6, 1.6, 0]]
)
turn = np.radians(30)
machines = {
    "do nothing": np.eye(2),
    "stretch": np.array([[2, 0], [0, 0.5]]),
    "flip": np.array([[-1, 0], [0, 1]]),
    "turn 30°": np.array([[np.cos(turn), -np.sin(turn)], [np.sin(turn), np.cos(turn)]]),
    "lean": np.array([[1, 0.5], [0, 1]]),
}

plt.figure(figsize=(11, 2.8))
for place, (name, matrix) in enumerate(machines.items(), start=1):
    x, y = matrix @ letter_f
    plt.subplot(1, 5, place)
    plt.fill(x, y, alpha=0.6, edgecolor="black")
    plt.title(name)
    plt.axis("square")
    plt.axis([-3, 5, -2, 6])
    plt.grid(alpha=0.4)
plt.show()
