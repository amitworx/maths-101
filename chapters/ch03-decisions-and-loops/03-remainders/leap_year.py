"""Is it a leap year?"""

year = 2100

if year % 400 == 0:
    leap = True
elif year % 100 == 0:
    leap = False
else:
    leap = year % 4 == 0

print(year, leap)
