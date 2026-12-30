"""Written the same, or equal in value?"""

import sympy as sp

x = sp.symbols("x")
left = (x + 1) ** 2
right = x**2 + 2 * x + 1

print(left == right)
print(sp.simplify(left - right) == 0)
print(left.equals(right))
