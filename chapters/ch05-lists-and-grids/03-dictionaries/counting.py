"""Counting how often each digit appears."""

digits = str(2**1000)[:40]

counts = {}
for digit in digits:
    counts[digit] = counts.get(digit, 0) + 1

for digit in sorted(counts):
    print(digit, "*" * counts[digit])
