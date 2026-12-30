"""A calculator that lets you choose the operation."""


def share(a, b):
    """Return a sentence about dividing a by b."""
    if b == 0:
        return "Nobody can divide by zero."
    return f"{a} ÷ {b} = {a / b:.4f}"


def power(a, b):
    """Return a sentence about a to the power b."""
    return f"{a} to the power {b} = {a**b}"


def main():
    a = int(input("First whole number: "))
    b = int(input("Second whole number: "))
    choice = input("Type divide or power: ").strip().lower()

    if choice == "divide":
        print(share(a, b))
    elif choice == "power":
        print(power(a, b))
    else:
        print(f"Sorry, I don't know how to {choice}.")


main()
