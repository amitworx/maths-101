"""Paying interest more and more often."""

for times in (1, 2, 12, 365, 31_536_000):
    print(f"{times:>10,} times a year: {(1 + 1 / times) ** times:.6f}")
