"""Exercise 1: a bill with two rates."""

for units in (100, 260):
    if units <= 100:
        bill = units * 5
    else:
        bill = 100 * 5 + (units - 100) * 8
    print(f"{units} units: {bill} rupees")
