"""A dictionary of formulas."""

import math

areas = {
    "square": lambda size: size**2,
    "circle": lambda size: math.pi * size**2,
    "cube surface": lambda size: 6 * size**2,
}

for name, formula in areas.items():
    print(f"{name:<13}{formula(3):8.2f}")
