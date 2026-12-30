"""The times table as a grid."""

import numpy as np

size = 10
table = np.zeros((size, size), dtype=int)
for row in range(size):
    for column in range(size):
        table[row, column] = (row + 1) * (column + 1)

for row in table:
    print("".join(f"{number:4}" for number in row))

diagonal = [int(table[i, i]) for i in range(size)]
print("Diagonal:", diagonal)
print("Same when flipped?", (table == table.T).all())
print("Sum of the whole table:", table.sum())
print("Sum of 1 to 10, squared:", sum(range(1, 11)) ** 2)
