"""Fractions that stay fractions."""

import sympy as sp

third = sp.Rational(1, 3)
print(third + sp.Rational(1, 6))
print(third * 3 == 1)
print(1 / 3 + 1 / 6)
print(sp.pi, sp.pi.evalf(20))
