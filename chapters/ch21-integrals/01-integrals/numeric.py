"""Find an area with numbers only."""

import numpy as np


def area_under(f, start, stop, pieces=1000):
    """Return the area under f, using thin slices with slanted tops."""
    x = np.linspace(start, stop, pieces + 1)
    y = f(x)
    width = (stop - start) / pieces
    return width * (y.sum() - (y[0] + y[-1]) / 2)


print(area_under(lambda x: x**2, 0, 3).round(5))
bell = area_under(lambda x: np.exp(-(x**2)), -8, 8)
print(f"{bell:.10f}")
print(f"{np.sqrt(np.pi):.10f}")
