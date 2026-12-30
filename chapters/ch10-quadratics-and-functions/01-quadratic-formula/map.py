"""Which quadratics have real roots?"""

import matplotlib.pyplot as plt
import numpy as np

b = np.linspace(-6, 6, 400)
c = np.linspace(-4, 10, 400).reshape(400, 1)  # stand it up as a column
inside = b**2 - 4 * c  # every b with every c

plt.imshow(
    inside >= 0, origin="lower", extent=[-6, 6, -4, 10], aspect="auto", alpha=0.6
)
plt.plot(b, b**2 / 4, color="black")
plt.text(0, 7, "no real roots", ha="center", color="white")
plt.text(0, -2, "two real roots", ha="center")
plt.xlabel("b")
plt.ylabel("c")
plt.show()
