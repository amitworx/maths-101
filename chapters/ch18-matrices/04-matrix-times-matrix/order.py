"""Turn then flip isn't flip then turn."""

import numpy as np

turn = np.array([[0, -1], [1, 0]])  # a quarter turn to the left
flip = np.array([[-1, 0], [0, 1]])  # left becomes right

print(flip @ turn)
print(turn @ flip)
