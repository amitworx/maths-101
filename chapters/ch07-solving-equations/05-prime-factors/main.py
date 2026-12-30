"""Breaking numbers into primes."""

import sympy as sp

print(sp.factorint(60))
print(sp.factorint(2027))

for n in (60, 84, 97, 1001):
    pieces = [f"{p}^{k}" if k > 1 else str(p) for p, k in sp.factorint(n).items()]
    print(n, "=", " × ".join(pieces))
