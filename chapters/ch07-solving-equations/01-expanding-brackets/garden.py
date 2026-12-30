"""Draw the garden that shows what (a + b) squared is made of."""

import matplotlib.pyplot as plt

a, b = 5, 2
pieces = [
    (0, 0, a, a, "a²", "tab:green"),
    (a, 0, b, a, "ab", "tab:orange"),
    (0, a, a, b, "ab", "tab:orange"),
    (a, a, b, b, "b²", "tab:blue"),
]
for left, bottom, width, height, label, colour in pieces:
    plt.fill_between(
        [left, left + width], bottom, bottom + height, color=colour, alpha=0.4, ec="k"
    )
    plt.text(left + width / 2, bottom + height / 2, label, ha="center", fontsize=16)

plt.axis("scaled")
plt.axis("off")
plt.show()
