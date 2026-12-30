"""The laws of exponents with symbols."""

import sympy as sp

x, y = sp.symbols("x y", positive=True)
a, b = sp.symbols("a b")

print(sp.powsimp(x**a * x**b))
print(sp.powsimp(x**a / x**b))
print(sp.simplify((x**a) ** 2))
print(sp.expand((x * y) ** a))
print(sp.expand(x ** (a + 2)))
