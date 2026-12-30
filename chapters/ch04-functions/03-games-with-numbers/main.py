"""Guess the number, with hints."""

import random


def hint(guess, secret):
    """Compare a guess with the secret number."""
    if guess < secret:
        return "Higher!"
    if guess > secret:
        return "Lower!"
    return "Yes!"


def play(secret):
    """Let the player guess until they find the secret. Return the number of tries."""
    tries = 0
    answer = ""
    while answer != "Yes!":
        guess = int(input("Your guess: "))
        answer = hint(guess, secret)
        tries += 1
        print(answer)
    return tries


random.seed(11)  # remove this line for a new number each time
tries = play(random.randint(1, 100))
print(f"You needed {tries} tries.")
