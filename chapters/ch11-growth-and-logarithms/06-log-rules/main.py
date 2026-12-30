"""Three rules for logarithms."""

import math

a, b = 40, 8

print(math.isclose(math.log(a * b), math.log(a) + math.log(b)))
print(math.isclose(math.log(a / b), math.log(a) - math.log(b)))
print(math.isclose(math.log(a**3), 3 * math.log(a)))
print(math.isclose(math.log(a + b), math.log(a) + math.log(b)))
