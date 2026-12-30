"""Every growth rate in one picture."""

import matplotlib.pyplot as plt
import numpy as np

r = np.linspace(2.5, 4, 1500)
x = np.full(r.shape, 0.2)

for _ in range(500):  # let everything settle down first
    x = r * x * (1 - x)

plt.figure(figsize=(9, 5))
for _ in range(150):
    x = r * x * (1 - x)
    plt.plot(r, x, ",", color="darkblue", alpha=0.4)

plt.xlabel("growth rate r")
plt.ylabel("how full the pond is")
plt.show()
