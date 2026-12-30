"""Year numbers that read the same backwards."""

years = [year for year in range(1900, 2500) if str(year) == str(year)[::-1]]
print(years)
