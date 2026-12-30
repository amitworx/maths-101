"""Exercise 3: a cup of tea cools down."""

import math

minutes = math.log((60 - 25) / (90 - 25)) / math.log(0.94)
print(f"{minutes:.1f} minutes")
print(f"Check: {25 + 65 * 0.94**minutes:.1f}°C")
