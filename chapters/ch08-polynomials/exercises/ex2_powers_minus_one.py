"""Exercise 2: dividing powers minus one."""

import sympy as sp

x = sp.symbols("x")
for power in (4, 5):
    print(sp.div(x**power - 1, x - 1, x))
