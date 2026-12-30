"""Find whole-number right triangles."""

import math


def triples(limit):
    """Return all triples a < b < c with c up to the limit."""
    found = []
    for a in range(1, limit):
        for b in range(a + 1, limit):
            c = math.isqrt(a * a + b * b)
            if c <= limit and c * c == a * a + b * b:
                found.append((a, b, c))
    return found


all_triples = triples(50)
print(len(all_triples), "triples")
basic = [t for t in all_triples if math.gcd(*t) == 1]
print("basic ones:", basic)
