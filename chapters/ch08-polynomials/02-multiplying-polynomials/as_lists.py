"""Multiplying polynomials stored as lists."""


def multiply(p, q):
    """Multiply two polynomials given as lists, lowest power first."""
    result = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


print(multiply([3, 2], [4, 1]))
print(multiply([1, 1], [1, 1]))
print(multiply([1, 2, 1], [1, 1]))
