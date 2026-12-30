"""Four points on a plane."""

import matplotlib.pyplot as plt

plt.plot(3, 2, "o", label="(3, 2)")
plt.plot(-4, 1, "s", label="(-4, 1)")
plt.plot(-2, -3, "^", label="(-2, -3)")
plt.plot(2, -4, "D", label="(2, -4)")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.axis("square")
plt.axis([-5, 5, -5, 4])
plt.grid(alpha=0.4)
plt.xlabel("x")
plt.ylabel("y")
plt.legend()
plt.show()
