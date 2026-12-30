"""Exercise 5: the longest Collatz journey up to 30."""

best_start = 1
most_steps = 0

for start in range(1, 31):
    n = start
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1  # an if on one line
        steps += 1
    if steps > most_steps:
        best_start = start
        most_steps = steps

print(f"{best_start} takes {most_steps} steps")
