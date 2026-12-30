"""Exercise 3: the determinant is an area."""

import numpy as np

square = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])
A = np.array([[3, 1], [1, 2]])
x, y = A @ square
area = abs(sum(x[i] * y[(i + 1) % 4] - x[(i + 1) % 4] * y[i] for i in range(4))) / 2
print("Area:", area)
print("Determinant:", np.linalg.det(A).round(10))
