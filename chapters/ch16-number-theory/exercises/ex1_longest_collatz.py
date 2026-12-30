"""Exercise 1: the longest path below 10,000."""


def steps(n):
    """Return the number of steps from n to 1."""
    count = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        count += 1
    return count


best = max(range(1, 10_000), key=steps)
print(f"{best} takes {steps(best)} steps")
