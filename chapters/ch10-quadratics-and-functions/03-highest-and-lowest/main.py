"""The highest and lowest values on a stretch."""

import numpy as np

x = np.linspace(0, 10, 10_001)
y = x * np.sin(x)

print(f"Highest: {y.max():.3f} at x = {x[y.argmax()]:.3f}")
print(f"Lowest:  {y.min():.3f} at x = {x[y.argmin()]:.3f}")
