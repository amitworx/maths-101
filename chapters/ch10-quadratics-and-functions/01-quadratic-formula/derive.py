"""Let SymPy find the quadratic formula."""

import sympy as sp

a, b, c, x = sp.symbols("a b c x")
for root in sp.solve(a * x**2 + b * x + c, x):
    print(root)
