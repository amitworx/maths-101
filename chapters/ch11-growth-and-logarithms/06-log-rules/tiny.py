"""Logarithms keep tiny products alive."""

import numpy as np

chances = np.full(1000, 0.4)  # a thousand copies of 0.4

print(np.prod(chances))
log10_answer = np.sum(np.log10(chances))
print(f"about 10 to the power {log10_answer:.1f}")
