"""Find the eigenvalues with algebra."""

import sympy as sp

lam = sp.symbols("lambda")
A = sp.Matrix([[2, 1], [1, 2]])

polynomial = (A - lam * sp.eye(2)).det()
print(sp.expand(polynomial))
print(sp.solve(polynomial, lam))
print("sum:", A.trace(), " product:", A.det())
