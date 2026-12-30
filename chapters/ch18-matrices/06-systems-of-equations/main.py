"""Find two prices from two bills."""

import numpy as np

A = np.array([[2, 3], [1, 5]])
bills = np.array([520, 540])

prices = np.linalg.solve(A, bills)
print(prices.round(2))
print((A @ prices).round(2))
