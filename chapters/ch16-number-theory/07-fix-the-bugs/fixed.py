"""The three functions, put right."""

import math


def is_square(n):
    return math.isqrt(n) ** 2 == n


def divisors(n):
    small = [d for d in range(1, math.isqrt(n) + 1) if n % d == 0]
    return sorted(set(small + [n // d for d in small]))


def is_prime(n):
    if n < 2:
        return False
    return all(n % d != 0 for d in range(2, math.isqrt(n) + 1))


print(is_square(25), is_square(10**32 + 1))
print(divisors(36))
print(is_prime(7), is_prime(9), is_prime(2), is_prime(1))
