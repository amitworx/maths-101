"""Three functions worth testing."""


def is_leap_year(year):
    """Return True if the year has 366 days."""
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def average(a, b):
    """Return the number halfway between a and b."""
    return (a + b) / 2


def round_to_nearest(number, step):
    """Round to the nearest multiple of step, for example the nearest 5."""
    return round(number / step) * step


assert average(4, 10) == 7
assert average(-3, 3) == 0
assert is_leap_year(2028)
assert not is_leap_year(2100)
assert round_to_nearest(43, 5) == 45
print("All checks passed.")
