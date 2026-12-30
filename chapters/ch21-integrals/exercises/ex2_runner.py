"""Exercise 2: how far did the runner go?"""

import numpy as np

speed = np.array([0, 5, 7, 7.5, 7, 6, 3])
print(f"About {np.trapezoid(speed, dx=10):.0f} metres")
