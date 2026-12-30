"""Adding polynomials stored as lists."""


def add(p, q):
    """Add two polynomials given as lists, highest power first."""
    size = max(len(p), len(q))
    p = [0] * (size - len(p)) + p  # fill up with zeros on the left
    q = [0] * (size - len(q)) + q
    return [a + b for a, b in zip(p, q, strict=True)]


print(add([3, 5, 2], [1, -2, 4, -7]))
