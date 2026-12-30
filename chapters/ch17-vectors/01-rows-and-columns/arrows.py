"""Draw vectors as arrows."""

import matplotlib.pyplot as plt
import numpy as np

vectors = {"a": np.array([4, 1]), "b": np.array([1, 3]), "c": np.array([-3, -2])}

for (name, v), colour in zip(
    vectors.items(), ["tab:blue", "tab:orange", "tab:green"], strict=True
):
    plt.arrow(
        0,
        0,
        *v,
        width=0.06,
        length_includes_head=True,
        color=colour,
        label=f"{name} = {v}",
    )

plt.axis("square")
plt.axis([-4, 5, -4, 5])
plt.grid(alpha=0.4)
plt.legend()
plt.show()
