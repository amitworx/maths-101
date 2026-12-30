"""Exercise 2: the smallest friendly pair."""


def divisor_sum(n):
    """Return the sum of the divisors of n that are smaller than n."""
    return sum(d for d in range(1, n // 2 + 1) if n % d == 0)


n = 2
while True:
    partner = divisor_sum(n)
    if partner != n and divisor_sum(partner) == n:
        break
    n += 1
print(n, "and", partner)
