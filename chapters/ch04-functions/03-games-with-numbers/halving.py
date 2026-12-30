"""How many guesses does halving need?"""


def guesses_needed(size):
    """Return the most guesses you need among this many numbers."""
    guesses = 0
    while size > 0:
        size //= 2
        guesses += 1
    return guesses


for size in (10, 100, 1000, 1_000_000):
    print(f"{size:>9,} numbers: at most {guesses_needed(size)} guesses")
