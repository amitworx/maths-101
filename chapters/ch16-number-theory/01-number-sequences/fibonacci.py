"""The ratio of neighbouring Fibonacci numbers."""

import math

a, b = 1, 1
for step in range(1, 21):
    a, b = b, a + b
    if step % 4 == 0:
        print(f"{b:>6} / {a:<6} = {b / a:.8f}")

print(f"golden ratio    = {(1 + math.sqrt(5)) / 2:.8f}")
