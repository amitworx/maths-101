"""How the error shrinks with every step."""

import matplotlib.pyplot as plt
import numpy as np

numbers = np.linspace(1, 100, 100)
guess = np.full(100, 10.0)
errors = []
for _ in range(6):
    guess = (guess + numbers / guess) / 2
    errors.append(abs(guess - np.sqrt(numbers)))

plt.imshow(np.log10(np.array(errors) + 1e-16), aspect="auto", extent=[1, 100, 6.5, 0.5])
plt.colorbar(label="error as a power of ten")
plt.xlabel("number")
plt.ylabel("step")
plt.show()
