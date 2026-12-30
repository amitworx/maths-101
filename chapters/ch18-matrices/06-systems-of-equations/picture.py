"""Two equations as two lines."""

import matplotlib.pyplot as plt
import numpy as np

adult = np.linspace(0, 260, 2)
plt.plot(adult, (520 - 2 * adult) / 3, label="2a + 3c = 520")
plt.plot(adult, (540 - adult) / 5, label="a + 5c = 540")
plt.plot(140, 80, "o", color="tab:red", markersize=10)
plt.xlabel("adult ticket a")
plt.ylabel("child ticket c")
plt.grid(alpha=0.4)
plt.legend()
plt.show()
