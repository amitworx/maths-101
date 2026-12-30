"""How much does the shape really matter?"""

import matplotlib.pyplot as plt
import numpy as np

r = np.linspace(1.8, 6.5, 300)
metal = 2 * np.pi * r**2 + 2 * 330 / r
best = metal.min()

plt.plot(r, metal)
plt.plot(3.74, best, "o", label="least metal")
real = 3.1
extra = 2 * np.pi * real**2 + 2 * 330 / real
plt.plot(real, extra, "s", label="a typical can")
plt.xlabel("radius in cm")
plt.ylabel("metal in cm²")
plt.legend()
plt.grid(alpha=0.4)
plt.show()
print(f"A radius of {real} cm needs {extra / best - 1:.1%} more metal")
