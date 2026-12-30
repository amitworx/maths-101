"""Discount first, or tax first?"""

import math

price = 641.5
discount_first = price * 0.90 * 1.18
tax_first = price * 1.18 * 0.90
print(f"{discount_first:.2f} and {tax_first:.2f}")
print(math.isclose(discount_first, tax_first))
