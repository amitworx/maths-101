"""Look for perfect numbers."""


def divisor_sum(n):
    """Return the sum of the divisors of n that are smaller than n."""
    total = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
        d += 1
    return total


perfect = [n for n in range(2, 10_000) if divisor_sum(n) == n]
print(perfect)
