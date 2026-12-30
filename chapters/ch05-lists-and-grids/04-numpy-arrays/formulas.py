"""One formula for many numbers."""

import numpy as np

celsius = np.array([31.5, 33.0, 29.8, 35.2, 36.1, 34.4, 30.0])
fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit.round(1))
print(celsius.mean().round(1), celsius.max())
print(celsius > 33)
print(celsius[celsius > 33])
