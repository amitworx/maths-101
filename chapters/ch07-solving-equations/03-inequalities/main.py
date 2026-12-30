"""How many rides can you afford?"""

import sympy as sp

rides = sp.symbols("rides", real=True)

print(sp.solve(120 + 45 * rides <= 500, rides))
print(sp.solve_univariate_inequality(120 + 45 * rides <= 500, rides, relational=False))
print(float(sp.Rational(76, 9)))
