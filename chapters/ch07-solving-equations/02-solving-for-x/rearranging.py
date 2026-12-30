"""Turning a formula round."""

import sympy as sp

distance, speed, time = sp.symbols("distance speed time", positive=True)
formula = sp.Eq(distance, speed * time)

print("time  =", sp.solve(formula, time)[0])
print("speed =", sp.solve(formula, speed)[0])

r, area = sp.symbols("r area", positive=True)
print("r     =", sp.solve(sp.Eq(area, sp.pi * r**2), r)[0])
