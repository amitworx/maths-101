"""Exercise 1: eigenvalues by hand."""

import sympy as sp

lam = sp.symbols("lambda")
A = sp.Matrix([[5, 2], [2, 2]])
print(sp.factor((A - lam * sp.eye(2)).det()))
values = sp.solve((A - lam * sp.eye(2)).det(), lam)
print(values, sum(values) == A.trace(), values[0] * values[1] == A.det())
