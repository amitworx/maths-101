"""The shortcut across the park."""

import math

print(math.sqrt(300**2 + 400**2))
print(math.hypot(300, 400))
print(f"You save {300 + 400 - math.hypot(300, 400):.0f} metres")
