"""Save 1 rupee on day one, then double it every day. When do you pass ten million?"""

saved = 0
todays_amount = 1
day = 0

while saved < 10_000_000:
    day = day + 1
    saved = saved + todays_amount
    todays_amount = todays_amount * 2

print("Day", day, "- total saved:", saved)
