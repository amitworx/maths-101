"""Exercise 5: the same picture with a cube."""

import matplotlib.pyplot as plt
import numpy as np

real = np.linspace(-1.5, 1.5, 400)
imag = np.linspace(-1.5, 1.5, 400).reshape(400, 1)
c = real + 1j * imag

plt.figure(figsize=(9, 4))
for position, power in [(1, 3), (2, 4)]:
    z = np.zeros_like(c)
    count = np.zeros(c.shape, dtype=int)
    for _ in range(50):
        inside = abs(z) <= 2
        z[inside] = z[inside] ** power + c[inside]
        count[inside] += 1
    plt.subplot(1, 2, position)
    plt.imshow(np.log(count), origin="lower", cmap="inferno")
    plt.title(f"power {power}: {power - 1} large bulbs")
    plt.axis("off")
plt.show()
