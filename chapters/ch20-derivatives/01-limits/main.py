"""Creep up on a value that doesn't exist."""

import numpy as np

for x in (1, 0.1, 0.01, 0.001):
    print(
        f"x = {x:<6} from the right {np.sin(x) / x:.8f}, from the left {np.sin(-x) / -x:.8f}"
    )
