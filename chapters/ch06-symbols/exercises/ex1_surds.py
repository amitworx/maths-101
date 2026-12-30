"""Exercise 1: adding square roots."""

import sympy as sp

total = sp.sqrt(18) + sp.sqrt(50)  # 3√2 + 5√2
print(total)
print(total.evalf(8))
