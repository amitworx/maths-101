"""The biggest box, solved exactly."""

import sympy as sp

x = sp.symbols("x")
volume = x * (30 - 2 * x) * (20 - 2 * x)

for size in sp.solve(sp.diff(volume, x), x):
    print(
        size,
        "=",
        round(float(size), 3),
        "-> volume",
        round(float(volume.subs(x, size)), 1),
    )
