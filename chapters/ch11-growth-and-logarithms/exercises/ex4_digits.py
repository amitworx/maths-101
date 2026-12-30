"""Exercise 4: how many digits?"""

import math

print("Estimate:", 3 * 100 + 1)  # 2^1000 = (2^10)^100, about 10^300
print("With log10:", math.floor(1000 * math.log10(2)) + 1)
print("Counted:", len(str(2**1000)))
