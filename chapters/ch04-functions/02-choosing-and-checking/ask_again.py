"""Keep asking until we get a whole number."""


def ask_whole_number(question):
    """Ask until the person types a whole number."""
    while True:
        try:
            return int(input(question))
        except ValueError:
            print("Please use digits only, like 12.")


n = ask_whole_number("Your number: ")
print(f"{n} squared is {n**2}.")
