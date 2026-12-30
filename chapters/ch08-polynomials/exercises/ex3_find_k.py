"""Exercise 3: choose k so that x - 2 is a factor."""

import sympy as sp

x, k = sp.symbols("x k")
p = x**3 + k * x - 10
answer = sp.solve(p.subs(x, 2), k)[0]
print("k =", answer)
print(sp.factor(p.subs(k, answer)))
