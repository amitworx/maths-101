"""Exercise 2: a mother and her son."""

import sympy as sp

son = sp.symbols("son")
answer = sp.solve(sp.Eq(4 * son + 20, 2 * (son + 20)), son)[0]
print(f"The son is {answer} and the mother is {4 * answer}.")
print(f"In 20 years: {answer + 20} and {4 * answer + 20}.")
