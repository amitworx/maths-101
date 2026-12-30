"""Exercise 5: the most prime factors below 1000."""

import sympy as sp

most = 0
winners = []
for n in range(2, 1000):
    count = sum(sp.factorint(n).values())
    if count > most:
        most = count
        winners = [n]
    elif count == most:
        winners.append(n)

print(f"{most} prime factors: {winners}")
