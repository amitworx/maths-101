"""A power is repeated multiplication."""

base = 3
exponent = 5

result = 1
for step in range(1, exponent + 1):
    result *= base
    print(f"after step {step}: {result}")

print(result == base**exponent)
