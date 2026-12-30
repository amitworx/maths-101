"""Exercise 4: a field beside a river."""

import sympy as sp

side = sp.symbols("side")
area = side * (120 - 2 * side)
best = sp.solve(sp.diff(area, side), side)[0]
print(f"{best} m by {120 - 2 * best} m, area {area.subs(side, best)} m²")
