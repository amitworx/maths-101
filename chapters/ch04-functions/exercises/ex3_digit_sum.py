"""Exercise 3: digit sums and dividing by 9."""


def digit_sum(n):
    """Add up the digits of a whole number."""
    total = 0
    while n > 0:
        total += n % 10  # the last digit
        n //= 10  # remove it
    return total


assert digit_sum(2027) == 11
assert digit_sum(5) == 5

for n in range(1, 10_001):
    assert (n % 9 == 0) == (digit_sum(n) % 9 == 0)
print("The rule holds for every number up to 10,000.")
