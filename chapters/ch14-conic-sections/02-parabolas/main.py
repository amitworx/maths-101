"""Every point of a parabola is equally far from the focus and the line."""

import numpy as np

x = np.array([-4, -1, 0, 2, 6])
y = x**2 / 4

to_focus = np.hypot(x - 0, y - 1)
to_line = y - (-1)
print(to_focus)
print(to_line)
