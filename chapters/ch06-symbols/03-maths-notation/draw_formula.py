"""Draw a formula as a picture."""

import matplotlib.pyplot as plt

plt.figure(figsize=(4, 1.2))
plt.text(0.5, 0.5, r"$c = \sqrt{a^2 + b^2}$", fontsize=24, ha="center", va="center")
plt.axis("off")
plt.show()
