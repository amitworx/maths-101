"""The same calculation for several age groups at once."""

import numpy as np

nutrition = np.array([[130, 116, 296], [2.7, 9.0, 19.0], [28, 20, 4]])
vegetables = np.array([50, 2, 10])
groups = ["small", "medium", "large", "athlete"]
targets = np.array([[480, 660, 820, 850], [23, 32, 40, 65], [73, 98, 119, 90]])

amounts = np.linalg.solve(nutrition, targets - vegetables.reshape(3, 1))
print("grams of  rice   dal paneer")
for name, column in zip(groups, (100 * amounts).T, strict=True):
    print(f"{name:<8}" + "".join(f"{value:6.0f}" for value in column))
