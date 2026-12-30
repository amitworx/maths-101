"""A toy version of RSA."""

p, q = 211, 223  # the secret primes
n = p * q
secret = (p - 1) * (q - 1)
e = 17
d = pow(e, -1, secret)  # e × d leaves remainder 1

print("Tell everyone:", (n, e))
print("Keep secret:  ", d)


def lock(text):
    """Turn each letter into a locked number."""
    return [pow(ord(letter), e, n) for letter in text]


def unlock(numbers):
    """Turn locked numbers back into text."""
    return "".join(chr(pow(number, d, n)) for number in numbers)


message = lock("Meet me at 6")
print(message)
print(unlock(message))
