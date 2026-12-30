"""Find the weekday of any date from 1900 onwards."""

year = 1998
month = 8
day = 23

days = 0

for y in range(1900, year):
    if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
        days += 366
    else:
        days += 365

for m in range(1, month):
    if m == 2:
        days += 28
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
            days += 1
    elif m == 4 or m == 6 or m == 9 or m == 11:
        days += 30
    else:
        days += 31

days += day - 1
weekday = days % 7

print(f"{days} days after Monday, 1 January 1900")
print(f"Weekday number {weekday}, where 0 is Monday and 6 is Sunday")
