"""Exercise 4: Halley's comet."""

a, e = 17.83, 0.967
print(f"Closest {a * (1 - e):.2f} AU, farthest {a * (1 + e):.1f} AU")
print(f"One orbit takes {a**1.5:.0f} years")
