"""A picture that proves Pythagoras."""

import matplotlib.pyplot as plt

a, b = 3, 4
outer_x, outer_y = [0, a + b, a + b, 0], [0, 0, a + b, a + b]
inner_x, inner_y = [a, a + b, b, 0], [0, a, a + b, b]

plt.fill(outer_x, outer_y, color="tab:orange", alpha=0.4, edgecolor="black")
plt.fill(inner_x, inner_y, color="white", edgecolor="black")
plt.text((a + b) / 2, (a + b) / 2, "c²", fontsize=22, ha="center", va="center")
plt.text(a / 2, 0.15, "a", fontsize=14)
plt.text(a + b / 2, 0.15, "b", fontsize=14)
plt.axis("equal")
plt.axis("off")
plt.show()

print("big square:    ", (a + b) ** 2)
print("four triangles:", 4 * (a * b / 2))
print("what's left:   ", (a + b) ** 2 - 4 * (a * b / 2), "=", a**2 + b**2)
