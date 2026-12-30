"""Exercise 4: the best price for a cup of tea."""

import numpy as np

rise = np.arange(0, 34)
income = (20 + rise) * (200 - 6 * rise)
best = income.argmax()
print(
    f"Price {20 + rise[best]} rupees: {200 - 6 * rise[best]} cups, {income[best]} rupees"
)
print(f"At 20 rupees: {income[0]} rupees")
