"""Exercise 3: 100 as the sum of two primes."""

import sympy as sp

print([(p, 100 - p) for p in sp.primerange(2, 51) if sp.isprime(100 - p)])
