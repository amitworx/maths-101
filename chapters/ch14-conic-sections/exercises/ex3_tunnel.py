"""Exercise 3: does the truck fit?"""

import math

half_width, height = 5, 4
at_edge = height * math.sqrt(1 - (1.5 / half_width) ** 2)
print(f"The tunnel is {at_edge:.2f} m high at the truck's edge")
print("It fits, just!" if at_edge > 3.7 else "It doesn't fit.")
