"""Where one plan becomes cheaper than another."""

import sympy as sp

gb = sp.symbols("gb")
first = sp.solve(sp.Eq(25 * gb, 180 + 7 * gb), gb)[0]
second = sp.solve(sp.Eq(180 + 7 * gb, 399), gb)[0]

print(f"Basic up to {float(first):.1f} GB")
print(f"Plus from {float(first):.1f} to {float(second):.1f} GB")
print(f"Max above {float(second):.1f} GB")
