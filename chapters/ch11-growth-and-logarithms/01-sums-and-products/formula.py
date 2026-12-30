"""A formula for a whole family of sums."""

import sympy as sp

n, k = sp.symbols("n k", positive=True, integer=True)
print(sp.factor(sp.summation(k, (k, 1, n))))
print(sp.factor(sp.summation(k**2, (k, 1, n))))
print(sp.summation(1 / sp.Integer(2) ** k, (k, 1, sp.oo)))
