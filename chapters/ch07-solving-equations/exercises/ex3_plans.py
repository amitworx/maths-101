"""Exercise 3: when is the first plan cheaper?"""

import sympy as sp

minutes = sp.symbols("minutes", real=True)
same_price = sp.solve(sp.Eq(199 + sp.Rational(3, 2) * minutes, 349), minutes)[0]
print(f"The plans cost the same at {same_price} extra minutes.")
print(
    f"At {same_price - 1} minutes the first costs {199 + 1.5 * (same_price - 1):.2f}."
)
