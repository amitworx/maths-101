"""Check that the rays really bounce that way."""

import numpy as np

p = 1.5
for x in (0.5, 2, 3.5):
    y = x**2 / (4 * p)
    slope = x / (2 * p)  # the slope of the dish at this point
    surface = np.degrees(np.arctan(slope))
    out = np.degrees(np.arctan2(p - y, 0 - x)) % 360
    angle_in = 90 - surface  # between the incoming vertical ray and the dish
    angle_out = 180 + surface - out  # between the outgoing ray and the dish
    print(f"x = {x}: {angle_in:.2f}° in, {angle_out:.2f}° out")
