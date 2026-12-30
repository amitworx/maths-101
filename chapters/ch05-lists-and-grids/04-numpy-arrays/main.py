"""The same signs, a list and an array."""

import numpy as np

as_list = [2, 4, 6]
as_array = np.array([2, 4, 6])

print(as_list * 3)
print(as_array * 3)
print(as_list + [1, 1, 1])
print(as_array + [1, 1, 1])
