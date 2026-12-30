"""Design the best can with calculus."""

import sympy as sp

r, V = sp.symbols("r V", positive=True)
h = V / (sp.pi * r**2)
metal = 2 * sp.pi * r**2 + 2 * sp.pi * r * h

best = sp.solve(sp.diff(metal, r), r)[0]
size = {V: 330}
radius = float(best.subs(size))
height = float(h.subs(r, best).subs(size))

print(f"radius {radius:.2f} cm, height {height:.2f} cm")
print(f"metal {float(metal.subs(r, best).subs(size)):.1f} cm²")
print("height / radius =", sp.simplify(h.subs(r, best) / best))
