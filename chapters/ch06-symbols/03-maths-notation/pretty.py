"""Maths drawn with ordinary characters."""

import sympy as sp

x = sp.symbols("x")
sp.pprint((x**2 + 3) / (x - 1), use_unicode=True)
