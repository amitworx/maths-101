"""A grid of numbers with rows and columns."""

import numpy as np

# rows: three shops; columns: sales in four weeks
sales = np.array(
    [
        [12, 15, 14, 20],
        [8, 9, 11, 10],
        [20, 18, 25, 30],
    ]
)
print(sales.shape)
print(sales[2, 3])  # third shop, fourth week
print(sales[0])  # the whole first row
print(sales[:, 0])  # the whole first column

print(sales[:2, 1:3])  # first two shops, middle two weeks
print(sales.sum(axis=0))  # one total for each week
print(sales.sum(axis=1))  # one total for each shop
