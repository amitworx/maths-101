"""Finding prime factors with a loop."""


def prime_factors(n):
    """Return the prime factors of n in order, with repeats."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


print(prime_factors(360))
print(prime_factors(9991))
