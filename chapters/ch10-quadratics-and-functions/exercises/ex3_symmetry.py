"""Exercise 3: even, odd or neither."""

import numpy as np


def symmetry(f):
    """Say whether f looks even, odd or neither, by testing many points."""
    x = np.linspace(0.1, 5, 50)
    if np.allclose(f(-x), f(x)):
        return "even"
    if np.allclose(f(-x), -f(x)):
        return "odd"
    return "neither"


print("|x|:     ", symmetry(abs))
print("x² - 6x: ", symmetry(lambda x: x**2 - 6 * x))
print("1/x:     ", symmetry(lambda x: 1 / x))
print("x⁴ + 3:  ", symmetry(lambda x: x**4 + 3))
