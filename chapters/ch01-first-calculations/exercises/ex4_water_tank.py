"""Exercise 4: a cube-shaped tank that holds 3375 litres."""

import math

# 1 litre fills a cube with a side of 10 cm, so the side comes out in 10 cm steps.
print("Side in 10 cm steps:", round(math.cbrt(3375), 6))
print("Check:", 15**3)
