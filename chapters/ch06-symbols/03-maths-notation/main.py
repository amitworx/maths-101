"""SymPy writes LaTeX for you."""

import sympy as sp

x = sp.symbols("x")
expression = sp.sqrt(x**2 + 1) / (2 * x)

print(expression)
print(sp.latex(expression))
