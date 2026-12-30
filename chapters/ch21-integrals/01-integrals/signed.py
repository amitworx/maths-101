"""Areas below the axis are negative."""

import sympy as sp

x = sp.symbols("x")
print("one full wave:  ", sp.integrate(sp.sin(x), (x, 0, 2 * sp.pi)))
print("just the hill:  ", sp.integrate(sp.sin(x), (x, 0, sp.pi)))
print("total distance: ", sp.integrate(sp.Abs(sp.sin(x)), (x, 0, 2 * sp.pi)))
