"""Undo a derivative with SymPy."""

import sympy as sp

t, x = sp.symbols("t x")
speed = sp.Rational(3, 10) * t * (10 - t)

distance = sp.integrate(speed, t)
print("distance:", distance)
print("its slope:", sp.expand(sp.diff(distance, t)), "=", sp.expand(speed))
print("from 0 to 10:", distance.subs(t, 10) - distance.subs(t, 0))
print("in one step: ", sp.integrate(speed, (t, 0, 10)))
print(sp.integrate(sp.cos(x), x), sp.integrate(1 / x, x), sp.integrate(sp.exp(x), x))
