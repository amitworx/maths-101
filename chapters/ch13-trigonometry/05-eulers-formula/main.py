"""Test Euler's formula."""

import numpy as np

theta = np.linspace(0, 2 * np.pi, 9)
left = np.exp(1j * theta)
right = np.cos(theta) + 1j * np.sin(theta)

print(np.allclose(left, right))
print(abs(left).round(10))
print(np.round(np.exp(1j * np.pi), 10))
