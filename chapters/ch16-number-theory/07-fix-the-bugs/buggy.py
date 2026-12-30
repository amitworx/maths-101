"""Three functions that work only sometimes."""

import math


def is_square(n):
    return math.sqrt(n) == int(math.sqrt(n))


def divisors(n):
    return [d for d in range(1, int(math.sqrt(n))) if n % d == 0]


def is_prime(n):
    for d in range(2, n):
        if n % d == 0:
            return False
        return True


print(is_square(25), is_square(10**32 + 1))
print(divisors(36))
print(is_prime(7), is_prime(9), is_prime(2))
