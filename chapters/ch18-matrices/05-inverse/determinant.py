"""The determinant tells you if there's a way back."""

import numpy as np

matrices = {
    "stretch": np.array([[2, 0], [0, 3]]),
    "lean": np.array([[1, 0.5], [0, 1]]),
    "flip": np.array([[-1, 0], [0, 1]]),
    "squash": np.array([[1, 2], [2, 4]]),
}
for name, matrix in matrices.items():
    print(f"{name:<8} determinant {np.linalg.det(matrix):.1f}")

try:
    np.linalg.inv(matrices["squash"])
except np.linalg.LinAlgError as error:
    print("squash:", error)
