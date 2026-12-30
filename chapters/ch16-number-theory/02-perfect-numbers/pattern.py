"""The pattern behind the perfect numbers."""

import sympy as sp

for n in (6, 28, 496, 8128):
    print(n, sp.factorint(n))

for p in range(2, 14):
    if sp.isprime(2**p - 1):
        print(
            f"2^{p} - 1 = {2**p - 1} is prime, so {2 ** (p - 1) * (2**p - 1)} is perfect"
        )
