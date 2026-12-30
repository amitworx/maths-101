"""Exercise 2: prime numbers below 100."""


def is_prime(n):
    """Return True if n is a prime number."""
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:  # a bigger divisor would have a smaller partner
        if n % divisor == 0:
            return False
        divisor += 1
    return True


assert is_prime(2)
assert is_prime(97)
assert not is_prime(1)
assert not is_prime(91)  # 7 times 13

count = 0
for n in range(100):
    if is_prime(n):
        count += 1
print(f"{count} primes below 100")
