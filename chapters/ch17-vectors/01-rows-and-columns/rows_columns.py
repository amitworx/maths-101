"""Plain vectors, rows and columns."""

import numpy as np

plain = np.array([1, 2, 3])
row = np.array([[1, 2, 3]])
column = np.array([[1], [2], [3]])

print("plain: ", plain.shape)
print("row:   ", row.shape)
print("column:", column.shape)
print(column)
print(row.T.shape, plain.T.shape)
