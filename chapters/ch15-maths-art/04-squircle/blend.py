"""Blend one shape into another."""

import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(0, 2 * np.pi, 800)
circle = np.exp(1j * t)
square = circle / np.maximum(abs(circle.real), abs(circle.imag))
flower = circle * (1 + 0.35 * np.cos(5 * t))

plt.figure(figsize=(10, 2.2))
stages = [(square, circle, m) for m in (0, 0.5, 1)] + [
    (circle, flower, m) for m in (0.5, 1)
]
for place, (first, second, mix) in enumerate(stages, start=1):
    shape = (1 - mix) * first + mix * second
    plt.subplot(1, 5, place)
    plt.fill(shape.real, shape.imag, color=plt.cm.plasma(place / 6))
    plt.axis("equal")
    plt.axis("off")
plt.show()
