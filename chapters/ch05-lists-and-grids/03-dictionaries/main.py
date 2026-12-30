"""Prices you can look up by name."""

prices = {"apple": 30, "banana": 6, "mango": 45}

print(prices["mango"])
prices["papaya"] = 60  # add a new pair
prices["apple"] = 28  # change an old one
print(prices)
print(len(prices))

print(prices.get("grape", "not sold here"))
