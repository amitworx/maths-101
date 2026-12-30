"""Why SymPy asks for a promise."""

import sympy as sp

x = sp.symbols("x")
p = sp.symbols("p", positive=True)

print(sp.sqrt(x**2))
print(sp.sqrt(p**2))
print(sp.sqrt((-5) ** 2))
