"""Use formulas for real calculations."""

import sympy as sp

r, h = sp.symbols("r h", positive=True)
cylinder = sp.pi * r**2 * h

glass = cylinder.subs({r: 3, h: 12})
print(glass)
print(f"{glass.evalf():.0f} cm³ of water")

print(cylinder.subs(r, 2 * r) / cylinder)
print(cylinder.subs(h, 2 * h) / cylinder)
