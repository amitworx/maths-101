"""Lines from one point to another."""

import matplotlib.pyplot as plt

# from (1, 1) to (5, 4)
plt.plot([1, 5], [1, 4], "-o", label="(1, 1) to (5, 4)")
# from (1, 4) to (5, 0)
plt.plot([1, 5], [4, 0], "--s", label="(1, 4) to (5, 0)")

plt.axis([0, 6, -1, 5])
plt.grid(alpha=0.4)
plt.legend()
plt.show()
