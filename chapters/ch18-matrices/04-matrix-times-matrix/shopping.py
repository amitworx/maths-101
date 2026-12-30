"""Costs of three dishes in two shops."""

import numpy as np

#                  flour, sugar, butter  (in kg)
recipes = np.array([[0.5, 0.2, 0.25], [1.0, 0.0, 0.1], [0.3, 0.4, 0.3]])
#                 shop A, shop B
prices = np.array([[45, 40], [50, 58], [560, 590]])

print((recipes @ prices).round(1))
