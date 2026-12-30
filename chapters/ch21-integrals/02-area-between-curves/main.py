"""The area between a parabola and a line."""

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

x = sp.symbols("x")
upper = 6 - x**2
lower = x

start, stop = sp.solve(sp.Eq(upper, lower), x)
area = sp.integrate(upper - lower, (x, start, stop))
print(f"They meet at {start} and {stop}")
print(f"Area: {area} = {float(area):.3f}")

points = np.linspace(-4, 3.5, 300)
inside = np.linspace(float(start), float(stop), 200)
plt.plot(points, 6 - points**2, label="6 - x²")
plt.plot(points, points, label="x")
plt.fill_between(inside, 6 - inside**2, inside, alpha=0.3)
plt.legend()
plt.grid(alpha=0.4)
plt.show()
