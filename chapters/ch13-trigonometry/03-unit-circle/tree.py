"""Measure a tree without climbing it."""

import math

distance = 20  # metres from the tree
angle = 37  # degrees up to the top, seen from eye level
eye_height = 1.6

height = eye_height + distance * math.tan(math.radians(angle))
print(f"The tree is {height:.1f} m tall")

# The other way round: which angle belongs to a slope of 8 %?
print(f"An 8% slope is {math.degrees(math.atan(0.08)):.1f} degrees")
