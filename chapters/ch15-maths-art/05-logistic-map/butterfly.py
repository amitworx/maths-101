"""Two ponds that start almost the same."""

import matplotlib.pyplot as plt
import numpy as np

years = 50
first, second = np.zeros(years), np.zeros(years)
first[0], second[0] = 0.2, 0.2000001
for n in range(years - 1):
    first[n + 1] = 3.9 * first[n] * (1 - first[n])
    second[n + 1] = 3.9 * second[n] * (1 - second[n])

apart = np.flatnonzero(abs(first - second) > 0.1)[0]
print(f"They differ by more than 0.1 after {apart} years")

plt.figure(figsize=(9, 3.2))
plt.plot(first, "o-", markersize=3, label="start 0.2")
plt.plot(second, "s--", markersize=3, label="start 0.2000001")
plt.xlabel("year")
plt.legend(loc="lower left")
plt.show()
