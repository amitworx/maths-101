"""Does the sequence settle down?"""

import numpy as np

n = np.array([1, 10, 100, 1000, 10_000, 100_000], dtype=float)

print("n/(n+1):   ", (n / (n + 1)).round(5))
print("nth root n:", (n ** (1 / n)).round(5))
print("√n:        ", np.sqrt(n).round(2))
print("(-1)^n:    ", [(-1) ** k for k in range(6)])
