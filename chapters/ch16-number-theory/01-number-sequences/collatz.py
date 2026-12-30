"""Halve it, or triple it and add one."""


def collatz(n):
    """Return the whole path from n down to 1."""
    path = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        path.append(n)
    return path


print(collatz(6))
for start in (7, 26, 27):
    path = collatz(start)
    print(f"{start}: {len(path) - 1} steps, highest point {max(path)}")
