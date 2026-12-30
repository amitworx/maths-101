"""A chessboard of zeros and ones."""

import numpy as np

board = np.zeros((8, 8), dtype=int)
for row in range(8):
    for column in range(8):
        board[row, column] = (row + column) % 2

print(board)
