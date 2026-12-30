"""The most useful number formats."""

population = 1428627663
print(f"{population:,}")  # commas every three digits
print(f"{2 / 3:.4f}")  # four decimal places
print(f"{0.185:.1%}")  # as a percentage
print(f"{42:>8}|")  # pushed to the right, 8 characters wide
print(f"{42:<8}|")  # pushed to the left
print(f"{7:03}")  # padded with zeros
