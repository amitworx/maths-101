"""Exercise 5: a throw on the Moon."""

import math

speed = 20
angle = math.radians(45)
for place, gravity in [("Earth", 9.81), ("Moon", 1.62)]:
    distance = speed**2 * math.sin(2 * angle) / gravity
    height = (speed * math.sin(angle)) ** 2 / (2 * gravity)
    print(f"{place}: {distance:.0f} m far and {height:.0f} m high")
