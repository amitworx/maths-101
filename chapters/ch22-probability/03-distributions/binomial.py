"""The exact chance of k heads in n tosses."""

import math


def chance(k, n, p=0.5):
    """Return the chance of exactly k successes in n tries."""
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


print([math.comb(4, k) for k in range(5)])
print(f"10 heads in 20: {chance(10, 20):.3f}")
print(f"15 or more in 20: {sum(chance(k, 20) for k in range(15, 21)):.3f}")
