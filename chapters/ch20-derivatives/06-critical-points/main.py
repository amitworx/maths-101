"""Find peaks and valleys exactly."""

import sympy as sp

x = sp.symbols("x")
f = x**3 - 6 * x**2 + 9 * x + 2

slope = sp.diff(f, x)
bend = sp.diff(slope, x)
for point in sp.solve(slope, x):
    kind = "valley" if bend.subs(x, point) > 0 else "peak"
    print(f"x = {point}: {kind}, height {f.subs(x, point)}")
