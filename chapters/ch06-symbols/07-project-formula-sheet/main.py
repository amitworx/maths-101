"""Draw a sheet of formulas."""

import matplotlib.pyplot as plt
import sympy as sp

r, h, a, b, s = sp.symbols("r h a b s", positive=True)

formulas = {
    "Area of a circle": sp.pi * r**2,
    "Volume of a cylinder": sp.pi * r**2 * h,
    "Volume of a sphere": sp.Rational(4, 3) * sp.pi * r**3,
    "Longest side of a right triangle": sp.sqrt(a**2 + b**2),
    "Height of an equilateral triangle": sp.sqrt(3) * s / 2,
}

plt.figure(figsize=(7, 4))
plt.axis("off")
plt.title("My formula sheet", fontsize=16)

y = 0.88
for name, formula in formulas.items():
    plt.text(0.02, y, name, fontsize=12, va="center")
    plt.text(0.68, y, f"${sp.latex(formula)}$", fontsize=16, va="center")
    y -= 0.2

plt.show()
