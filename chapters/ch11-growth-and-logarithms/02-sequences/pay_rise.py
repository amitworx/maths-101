"""Adding against multiplying."""

import matplotlib.pyplot as plt
import numpy as np

years = np.arange(0, 31)
offer_a = 500_000 + 40_000 * years
offer_b = 500_000 * 1.06**years

better = years[offer_b > offer_a]
print(f"B pays more from year {better[0]}")
print(f"Year 30: A pays {offer_a[30]:,} and B pays {offer_b[30]:,.0f}")

plt.plot(years, offer_a / 1000, "o-", label="A: add 40,000")
plt.plot(years, offer_b / 1000, "s-", label="B: add 6%")
plt.xlabel("Year")
plt.ylabel("Pay in thousands of rupees")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
