"""Draw any curve given as an equation in x and y."""

import matplotlib.pyplot as plt
import numpy as np


def draw(equation, size=5, **style):
    """Draw the points where equation(x, y) is zero."""
    line = np.linspace(-size, size, 600)
    X, Y = np.meshgrid(line, line)
    plt.contour(X, Y, equation(X, Y), levels=[0], **style)


draw(lambda x, y: x**2 + y**2 - 9, colors="tab:blue")
draw(lambda x, y: y - x**2 + 4, colors="tab:orange")
draw(lambda x, y: x**3 + y**3 - 6 * x * y, colors="tab:green")

plt.axis("equal")
plt.grid(alpha=0.4)
plt.show()
