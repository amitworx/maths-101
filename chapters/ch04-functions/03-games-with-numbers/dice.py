"""Rolling a die."""

import random

random.seed(4)  # remove this line for different rolls every time

for _ in range(6):
    print(random.randint(1, 6), end=" ")
print()
