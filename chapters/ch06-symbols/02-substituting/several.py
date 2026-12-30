"""Substituting several values, or a whole expression."""

import sympy as sp

length, width, side = sp.symbols("length width side")
perimeter = 2 * length + 2 * width

print(perimeter.subs({length: 9, width: 4}))
print(perimeter.subs({length: side, width: side}))
print(perimeter.subs(length, 3 * width))
