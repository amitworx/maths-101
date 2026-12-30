"""Search for whole-number answers with higher powers."""


def search(power, limit):
    """Return all (a, b, c) with a^power + b^power = c^power."""
    roots = {c**power: c for c in range(1, 2 * limit)}
    found = []
    for a in range(1, limit + 1):
        for b in range(a, limit + 1):
            total = a**power + b**power
            if total in roots:
                found.append((a, b, roots[total]))
    return found


for power in (2, 3, 4, 5):
    print(f"power {power}: {len(search(power, 300))} answers")
