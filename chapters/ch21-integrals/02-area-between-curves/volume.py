"""Volumes of shapes that you can spin."""

import sympy as sp

x, r, h = sp.symbols("x r h", positive=True)

ball = sp.integrate(sp.pi * (r**2 - x**2), (x, -r, r))
cone = sp.integrate(sp.pi * (r * x / h) ** 2, (x, 0, h))
print("ball:", ball)
print("cone:", cone)

vase = sp.lambdify(x, 4 + sp.sin(x / 3) * 1.5)
slices = [3.14159 * vase(0.1 * k + 0.05) ** 2 * 0.1 for k in range(250)]
print(f"a vase 25 cm high holds {sum(slices) / 1000:.2f} litres")
