"""Five sums that run and mislead."""

import sympy as sp

x = sp.symbols("x")

# 1. Solve x² = 25
print(sp.solve(x**2 == 25, x))

# 2. Expand (x + 2)²
print(x**2 + 2**2)

# 3. Is 3 a root of x² - 5x + 6?
print((x**2 - 5 * x + 6).subs(x, -3) == 0)

# 4. The quotient when x² + 3x + 5 is divided by x + 1
print((x**2 + 3 * x + 5) / (x + 1))

# 5. The gcd of 48 and 60, from their prime factors
print(sp.factorint(48).keys() & sp.factorint(60).keys())
