"""Always step sideways, and you walk in a circle."""

import matplotlib.pyplot as plt
import numpy as np

for steps, style in [(12, "o-"), (2000, "-")]:
    z = np.zeros(steps + 1, dtype=complex)
    z[0] = 1
    small = 2 * np.pi / steps
    for n in range(steps):
        z[n + 1] = z[n] + 1j * z[n] * small  # a little push to the side
    plt.plot(z.real, z.imag, style, markersize=4, label=f"{steps} steps")
    print(f"{steps} steps end at distance {abs(z[-1]):.3f}")

plt.axis("equal")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
