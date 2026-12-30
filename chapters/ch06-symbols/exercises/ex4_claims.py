"""Exercise 4: which claims are always true?"""

import sympy as sp

a, b = sp.symbols("a b", positive=True)
print(sp.expand((a - b) * (a + b)) == a**2 - b**2)
print((sp.sqrt(a + b) - sp.sqrt(a) - sp.sqrt(b)).subs({a: 9, b: 16}) == 0)
print(sp.expand((a * b) ** 2) == a**2 * b**2)
