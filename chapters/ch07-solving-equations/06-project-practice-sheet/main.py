"""Make a sheet of equations with whole-number answers."""

import random

import sympy as sp

x = sp.symbols("x")


def make_equation(rng):
    """Return an equation ax + b = cx + d and its whole-number answer."""
    answer = rng.randint(-9, 9)
    a = rng.randint(2, 9)
    c = rng.randint(1, a - 1)  # smaller than a, so the x terms never cancel
    b = rng.randint(-12, 12)
    d = a * answer + b - c * answer
    return sp.Eq(a * x + b, c * x + d), answer


def make_sheet(count, seed):
    """Return a list of equations. The same seed gives the same sheet."""
    rng = random.Random(seed)
    return [make_equation(rng) for _ in range(count)]


sheet = make_sheet(6, seed=2027)

print("Solve for x:")
for number, (equation, _) in enumerate(sheet, start=1):
    print(f"{number}. {equation.lhs} = {equation.rhs}")

print("\nAnswers:")
print(", ".join(f"{n}. x = {a}" for n, (_, a) in enumerate(sheet, start=1)))

for equation, answer in sheet:
    assert sp.solve(equation, x) == [answer]
print("All answers checked.")
