"""Find a whole circle from three points on its edge."""

import sympy as sp

a, b, r = sp.symbols("a b r", real=True)
points = [(0, 0), (8, 4), (12, 12)]  # in centimetres

equations = [sp.Eq((x - a) ** 2 + (y - b) ** 2, r**2) for x, y in points]
for solution in sp.solve(equations, [a, b, r]):
    print(solution)

radius = max(s[2] for s in sp.solve(equations, [a, b, r]))
print(f"The plate was {2 * float(radius):.1f} cm across")
