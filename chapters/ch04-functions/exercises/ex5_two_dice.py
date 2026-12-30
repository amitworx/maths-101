"""Exercise 5: how often do two dice add up to 7?"""

import random

random.seed(1)
rolls = 10_000
sevens = 0
for _ in range(rolls):
    if random.randint(1, 6) + random.randint(1, 6) == 7:
        sevens += 1

print(f"Share of sevens: {sevens / rolls:.3f}")
print(f"One in six:      {1 / 6:.3f}")
