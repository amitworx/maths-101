"""Exercise 1: Fahrenheit to Celsius."""


def celsius(fahrenheit):
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


assert celsius(32) == 0
assert celsius(212) == 100

for degrees in range(-100, 101):
    if celsius(degrees) == degrees:
        print(f"Both scales agree at {degrees} degrees.")
