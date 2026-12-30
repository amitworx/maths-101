"""The greatest common divisor."""

import math

samosas = 24
sweets = 36
bags = math.gcd(samosas, sweets)
print(f"{bags} bags with {samosas // bags} samosas and {sweets // bags} sweets each")

print(math.gcd(35, 64))
print(math.lcm(4, 6))
