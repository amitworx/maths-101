"""Joining questions with and, or, not."""

day = "Sunday"
hour = 15

is_weekend = day == "Saturday" or day == "Sunday"
is_open = 10 <= hour < 18

print(is_weekend, is_open)
print(is_weekend and is_open)  # both must be true
print(not is_open)  # flips the answer

if is_open and not is_weekend:
    print("Quiet time: go now!")
else:
    print("Expect a queue, or a closed door.")
