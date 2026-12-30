"""Find derivatives from the definition."""

import sympy as sp

x, h = sp.symbols("x h")

for f in (x**2, x**3, x**4):
    fraction = sp.expand((f.subs(x, x + h) - f) / h)
    print(f"{f}: {fraction}  ->  {sp.limit(fraction, h, 0)}")
