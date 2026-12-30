"""See complex roots as dark spots on a map."""

import matplotlib.pyplot as plt
import numpy as np

real = np.linspace(-2, 6, 400)
imag = np.linspace(-5, 5, 400).reshape(400, 1)  # a column
z = real + 1j * imag

size = abs(z**2 - 4 * z + 13)

plt.imshow(np.sqrt(size), origin="lower", extent=[-2, 6, -5, 5], cmap="magma")
plt.colorbar(label="square root of the size")
plt.plot([2, 2], [3, -3], "wo", fillstyle="none", markersize=14)
plt.axhline(0, color="white", linewidth=0.8)
plt.xlabel("real part")
plt.ylabel("imaginary part")
plt.show()
