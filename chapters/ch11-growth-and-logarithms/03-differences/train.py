"""Work out speed from a list of positions."""

import numpy as np

seconds = np.arange(0, 70, 10)
metres = np.array([0, 45, 180, 400, 650, 900, 1080])

speed = np.diff(metres) / np.diff(seconds)
print("Speed in m/s:  ", speed)
print("Speed in km/h: ", (speed * 3.6).round(0))
print("Change in speed:", np.diff(speed).round(1))
