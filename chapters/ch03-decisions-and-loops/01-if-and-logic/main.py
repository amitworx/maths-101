"""Choosing a ticket price."""

age = 67

if age < 12:
    price = 0
elif age >= 60:
    price = 100
else:
    price = 200

print(f"Age {age}: {price} rupees")
