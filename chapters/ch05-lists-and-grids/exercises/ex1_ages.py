"""Exercise 1: describing a list of ages."""

ages = [34, 7, 61, 25, 18, 42, 7]
in_order = sorted(ages)  # sorted makes a new list and leaves ages alone

print("Oldest:", max(ages), "Youngest:", min(ages))
print(f"Average: {sum(ages) / len(ages):.1f}")
print("In order:", in_order)
print("Median:", in_order[len(in_order) // 2])
