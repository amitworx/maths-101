"""A week of temperatures in a list."""

temperatures = [31.5, 33.0, 29.8, 35.2, 36.1, 34.4, 30.0]

print(len(temperatures))  # how many?
print(max(temperatures), min(temperatures))
print(f"Average: {sum(temperatures) / len(temperatures):.1f}")

print(temperatures[0])  # the first day
print(temperatures[3])  # the fourth day
print(temperatures[-1])  # the last day
