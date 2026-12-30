"""Exercise 2: when is there exactly one root?"""

import sympy as sp

k, x = sp.symbols("k x")
values = sp.solve(k**2 - 4 * 16, k)
print(values)
for value in values:
    print(sp.factor(x**2 + value * x + 16))
