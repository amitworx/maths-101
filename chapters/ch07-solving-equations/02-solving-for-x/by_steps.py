"""Solving an equation one step at a time."""

import sympy as sp

x = sp.symbols("x")
left = 5 * x - 7
right = 2 * x + 11

left, right = left - 2 * x, right - 2 * x
print(left, "=", right)
left, right = left + 7, right + 7
print(left, "=", right)
left, right = left / 3, right / 3
print(left, "=", right)
