"""Four derivatives bring you back to the start."""

import sympy as sp

x = sp.symbols("x")
f = sp.sin(x)
for step in range(5):
    print(step, f)
    f = sp.diff(f, x)

print(sp.diff(sp.exp(x), x), sp.diff(sp.log(x), x))
