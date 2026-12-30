"""Draw tangent lines to a curve."""

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = sp.symbols("x")
f = sp.sin(x) + x / 3
slope = sp.diff(f, x)
f_of, slope_of = sp.lambdify(x, f), sp.lambdify(x, slope)

points = np.linspace(-1, 7, 300)
plt.plot(points, f_of(points), linewidth=3)
for a in (0.5, 2.5, 5):
    near = np.linspace(a - 1.3, a + 1.3, 2)
    plt.plot(near, f_of(a) + slope_of(a) * (near - a), "--")
    plt.plot(a, f_of(a), "ko")
    print(f"at x = {a}: slope {slope_of(a):.3f}")
plt.grid(alpha=0.4)
plt.show()
