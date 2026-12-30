"""Exercise 3: a ball thrown upwards."""

import sympy as sp

t = sp.symbols("t", positive=True)
height = 1.5 + 14 * t - 4.9 * t**2
speed = sp.diff(height, t)

top = sp.solve(speed, t)[0]
ground = sp.solve(height, t)[0]
print(f"Top after {top:.2f} s, at {height.subs(t, top):.2f} m")
print(f"Lands after {ground:.2f} s at {abs(speed.subs(t, ground)):.1f} m/s")
