"""Exercise 3: two waves that are almost the same."""

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 120, 3000)
plt.figure(figsize=(9, 3))
plt.plot(x, np.sin(x) + np.sin(1.1 * x))
plt.title("The sound gets louder and softer: these are called beats")
plt.show()
