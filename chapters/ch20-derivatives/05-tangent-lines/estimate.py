"""Estimate a square root with a tangent line."""

import math

# The slope of √x at 100 is 1 / (2√100) = 0.05
for number in (101, 104, 120):
    estimate = 10 + 0.05 * (number - 100)
    print(f"√{number}: estimate {estimate:.4f}, exact {math.sqrt(number):.4f}")
