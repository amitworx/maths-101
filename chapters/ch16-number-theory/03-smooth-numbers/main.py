"""Find numbers with only small prime factors."""


def is_smooth(n, limit):
    """True if n has no prime factor above the limit."""
    for d in range(2, limit + 1):
        while n % d == 0:
            n //= d
    return n == 1


print([n for n in range(1, 61) if is_smooth(n, 5)])

for top in (100, 1000, 10_000):
    count = sum(is_smooth(n, 5) for n in range(1, top + 1))
    print(f"up to {top}: {count} smooth numbers")
