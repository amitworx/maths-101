"""Two names for one list."""

first = [1, 2, 3]
second = first
second.append(4)
print(first)

third = first.copy()
third.append(5)
print(first, third)
