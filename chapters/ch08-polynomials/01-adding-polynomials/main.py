"""Looking inside a polynomial."""

import sympy as sp

x = sp.symbols("x")
p = sp.Poly(3 * x**2 + 5 * x + 2, x)

print(p.degree())
print(p.all_coeffs())
print(p.eval(10))

q = sp.Poly(x**3 - 2 * x**2 + 4 * x - 7, x)
print((p + q).as_expr())
print((p - q).as_expr())
