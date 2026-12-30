"""Checking the three rules with symbols."""

import sympy as sp

a, b, c = sp.symbols("a b c")

print("Commutative: ", a * b == b * a)
print("Associative: ", (a + b) + c == a + (b + c))
print("Distributive:", sp.expand(a * (b + c)))
print("Same thing?  ", sp.expand(a * (b + c)) == a * b + a * c)
