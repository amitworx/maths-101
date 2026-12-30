"""Exercise 5: read a Caesar cipher."""


def shift(text, places):
    """Move each capital letter along the alphabet."""
    result = ""
    for letter in text:
        if letter.isalpha():
            letter = chr((ord(letter) - ord("A") + places) % 26 + ord("A"))
        result += letter
    return result


print(shift("PDWKV LV IXQ", -3))
