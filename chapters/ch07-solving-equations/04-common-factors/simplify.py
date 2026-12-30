"""Simplifying fractions with the gcd."""

import math

import sympy as sp

top, bottom = 84, 126
shared = math.gcd(top, bottom)
print(f"{top}/{bottom} = {top // shared}/{bottom // shared}")

x = sp.symbols("x")
print(sp.gcd(12 * x**3, 18 * x))
print(sp.simplify(12 * x**3 / (18 * x)))
