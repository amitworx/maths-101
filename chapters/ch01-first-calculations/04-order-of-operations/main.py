"""The order Python works in, and how brackets change it."""

print(40 + 3 * 25)  # a 40 rupee pen and three 25 rupee notebooks
print((40 + 3) * 25)  # brackets first: a different question
print(100 - 30 - 20)  # same rank, so left to right
print(100 - (30 - 20))
print(120 / 4 * 3)  # also left to right
print(120 / (4 * 3))
