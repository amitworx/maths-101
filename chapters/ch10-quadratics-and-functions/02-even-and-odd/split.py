"""Split a function into an even part and an odd part."""

import sympy as sp

x = sp.symbols("x")
f = (x + 1) ** 3

even = sp.expand((f + f.subs(x, -x)) / 2)
odd = sp.expand((f - f.subs(x, -x)) / 2)
print("even part:", even)
print("odd part: ", odd)
print(sp.expand(even + odd - f) == 0)
