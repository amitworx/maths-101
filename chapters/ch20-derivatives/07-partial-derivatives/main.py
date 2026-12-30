"""Slopes in two directions."""

import sympy as sp

x, y = sp.symbols("x y")
height = 9 - x**2 - 2 * y**2 + x * y

east = sp.diff(height, x)
north = sp.diff(height, y)
print("going east: ", east)
print("going north:", north)

here = {x: 1, y: 2}
print("at (1, 2):", (east.subs(here), north.subs(here)))
print("the top:  ", sp.solve([east, north], [x, y]))
