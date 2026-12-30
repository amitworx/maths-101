"""Exercise 3: the sum and product of the roots."""

import sympy as sp

x, p, q = sp.symbols("x p q")
roots = sp.solve(x**2 + 6 * x + 25, x)
print("Roots:", roots)
print("Sum:", sum(roots), " Product:", sp.expand(roots[0] * roots[1]))

# (x - p)(x - q) always gives minus the sum, and then the product
print(sp.collect(sp.expand((x - p) * (x - q)), x))
