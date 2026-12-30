"""Draw the Mandelbrot set."""

import matplotlib.pyplot as plt
import numpy as np


def mandelbrot(left, right, bottom, top, width=600, height=500, steps=80):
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


picture = mandelbrot(-2.1, 0.7, -1.2, 1.2)
plt.imshow(
    np.log(picture), origin="lower", extent=[-2.1, 0.7, -1.2, 1.2], cmap="inferno"
)
plt.xlabel("real part")
plt.ylabel("imaginary part")
plt.show()
