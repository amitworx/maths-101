"""Solve an equation by sliding down tangents."""

import sympy as sp

x = sp.symbols("x")
f = sp.cos(x) - x  # where does the cosine of x equal x?
f_of = sp.lambdify(x, f)
slope_of = sp.lambdify(x, sp.diff(f, x))

guess = 1.0
for step in range(1, 5):
    guess = guess - f_of(guess) / slope_of(guess)
    print(f"step {step}: {guess:.12f}")
