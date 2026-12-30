"""Turn rows into columns."""

import numpy as np

marks = np.array(
    [
        [72, 85, 90, 64],
        [88, 79, 93, 91],
        [55, 62, 70, 58],
    ]
)
print(marks.shape)
print(marks.T)
print(marks.T.shape)
