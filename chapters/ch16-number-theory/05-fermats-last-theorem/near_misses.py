"""Cubes that almost add up."""

near = []
for a in range(2, 200):
    for b in range(a, 200):
        total = a**3 + b**3
        c = round(total ** (1 / 3))
        if abs(total - c**3) == 1:
            near.append((a, b, c, total - c**3))

for a, b, c, off in near:
    print(f"{a}³ + {b}³ = {c}³ {'+' if off > 0 else '-'} 1")
