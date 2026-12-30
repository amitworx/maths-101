"""Exercise 5: a glass that's half full."""

import sympy as sp

x, level = sp.symbols("x level", positive=True)
volume = sp.integrate(sp.pi * sp.sqrt(x) ** 2, (x, 0, level))
full = volume.subs(level, 9)
half = sp.solve(sp.Eq(volume, full / 2), level)[0]
print(f"Fill it to {float(half):.2f} cm of 9 cm")
