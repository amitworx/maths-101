"""A recipe for right triangles."""

import sympy as sp

m, n = sp.symbols("m n")
a, b, c = m**2 - n**2, 2 * m * n, m**2 + n**2
print(sp.expand(a**2 + b**2 - c**2))

for values in [(2, 1), (3, 2), (10, 7)]:
    print(values, "->", [side.subs({m: values[0], n: values[1]}) for side in (a, b, c)])
