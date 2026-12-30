"""The exponential function and its mirror image."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-3, 3, 200)
positive = np.linspace(0.05, 6, 200)

plt.plot(x, np.exp(x), label="exp(x)")
plt.plot(positive, np.log(positive), "--", label="log(x)")
plt.plot([-3, 6], [-3, 6], ":", color="gray", label="y = x")
plt.axis("square")
plt.axis([-3, 6, -3, 6])
plt.grid(alpha=0.4)
plt.legend()
plt.show()
