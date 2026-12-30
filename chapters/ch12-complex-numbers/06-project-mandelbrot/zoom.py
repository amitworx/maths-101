"""Zoom in on the edge of the Mandelbrot set."""

import matplotlib.pyplot as plt
import numpy as np


def mandelbrot(left, right, bottom, top, width=500, height=500, steps=200):
    """Return a grid with the number of steps before each point escapes."""
    real = np.linspace(left, right, width)
    imag = np.linspace(bottom, top, height).reshape(height, 1)
    c = real + 1j * imag
    z = np.zeros_like(c)
    count = np.zeros(c.shape, dtype=int)
    for _ in range(steps):
        inside = abs(z) <= 2
        z[inside] = z[inside] ** 2 + c[inside]
        count[inside] += 1
    return count


centre, half = -0.745 + 0.113j, 0.008
picture = mandelbrot(
    centre.real - half, centre.real + half, centre.imag - half, centre.imag + half
)
plt.imshow(np.log(picture), origin="lower", cmap="inferno")
plt.axis("off")
plt.show()
