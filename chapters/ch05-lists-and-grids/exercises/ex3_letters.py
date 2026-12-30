"""Exercise 3: counting letters."""


def count_letters(word):
    """Return a dictionary of letters and how often each appears."""
    counts = {}
    for letter in word:
        counts[letter] = counts.get(letter, 0) + 1
    return counts


print(count_letters("mathematics"))
