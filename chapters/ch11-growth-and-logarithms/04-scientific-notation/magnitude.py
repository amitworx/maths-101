"""Split a number into its two parts."""

import math


def scientific(number):
    """Return the front part and the exponent of a positive number."""
    exponent = math.floor(math.log10(number))
    return number / 10**exponent, exponent


for number in (149_600_000_000, 2027, 7.5, 0.00042):
    front, exponent = scientific(number)
    print(f"{number} = {front:.3f} × 10^{exponent}")
