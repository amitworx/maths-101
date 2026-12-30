"""Complex numbers as points and arrows."""

import matplotlib.pyplot as plt

numbers = [3 + 4j, -2 + 1j, 1 - 3j]

for z in numbers:
    plt.plot([0, z.real], [0, z.imag], "-")
    plt.plot(z.real, z.imag, "o", label=f"{z}, size {abs(z):.2f}")

plt.axhline(0, color="black", linewidth=0.8)
plt.axvline(0, color="black", linewidth=0.8)
plt.axis("square")
plt.axis([-5, 6, -5, 6])
plt.xlabel("real part")
plt.ylabel("imaginary part")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
