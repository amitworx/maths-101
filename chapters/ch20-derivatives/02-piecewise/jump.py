"""A function with a jump."""


def parking(hours):
    """Return the price for parking this long."""
    return 40 if hours <= 2 else 90


for h in (0.1, 0.001, 0.00001):
    print(f"{h} before 2 hours: {parking(2 - h)},  {h} after: {parking(2 + h)}")
