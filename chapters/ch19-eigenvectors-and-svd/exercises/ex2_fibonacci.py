"""Exercise 2: Fibonacci numbers from a matrix."""

import numpy as np

F = np.array([[1, 1], [1, 0]])
v = np.array([1, 0])
numbers = []
for _ in range(10):
    numbers.append(int(v[0]))
    v = F @ v
print(numbers)
print("largest eigenvalue:", np.linalg.eigvalsh(F).max().round(6))
print("golden ratio:      ", round((1 + 5**0.5) / 2, 6))
