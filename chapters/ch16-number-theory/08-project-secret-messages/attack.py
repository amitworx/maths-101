"""Break the toy version by factoring."""

import sympy as sp

n, e = 47053, 17
p, q = sp.factorint(n)
d = pow(e, -1, (p - 1) * (q - 1))
print(f"Broken! p = {p}, q = {q}, d = {d}")

big = sp.nextprime(10**300) * sp.nextprime(3 * 10**300)
print(f"A serious n has about {len(str(big))} digits")
