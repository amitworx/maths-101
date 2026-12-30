"""Is a function even, odd, or neither?"""

import numpy as np


def symmetry(f):
    """Say whether f looks even, odd or neither, by testing many points."""
    x = np.linspace(0.1, 5, 50)
    if np.allclose(f(-x), f(x)):
        return "even"
    if np.allclose(f(-x), -f(x)):
        return "odd"
    return "neither"


print(symmetry(lambda x: x**2 + 1))
print(symmetry(lambda x: x**3 - x))
print(symmetry(lambda x: x**2 + x))
print(symmetry(lambda x: x**3 / (x**2 + 1)))
