"""The cost of a shopping basket."""

prices = {"apple": 28, "banana": 6, "mango": 45}
basket = {"banana": 12, "mango": 4}

total = 0
for fruit, count in basket.items():
    cost = prices[fruit] * count
    print(f"{count} × {fruit}: {cost}")
    total += cost
print("Total:", total)
