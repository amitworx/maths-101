"""Find the box with the largest volume."""

import numpy as np
import sympy as sp

x = sp.symbols("x")
volume = x * (30 - 2 * x) * (20 - 2 * x)

print(sp.expand(volume))
print(sp.solve(volume, x))

volume_of = sp.lambdify(x, volume)
sizes = np.arange(0, 10.01, 0.01)
volumes = volume_of(sizes)
best = sizes[volumes.argmax()]

print(f"Cut squares of {best:.2f} cm for {volumes.max():.0f} cm³")
print(f"With 2 cm squares: {volume_of(2):.0f} cm³")
print(f"With 5 cm squares: {volume_of(5):.0f} cm³")
