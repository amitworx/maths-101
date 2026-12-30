"""Dividing by a negative number flips the sign."""

import sympy as sp

x = sp.symbols("x", real=True)
print(sp.solve_univariate_inequality(-2 * x < 10, x))
print(sp.solve_univariate_inequality(x**2 < 9, x))
print(sp.solve_univariate_inequality(x**2 > 9, x))
