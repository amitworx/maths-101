"""Exercise 5: the long days of London."""

import numpy as np

day = np.arange(1, 366)
declination = np.radians(-23.44 * np.cos(2 * np.pi * (day + 10) / 365))
hours = 24 / np.pi * np.arccos(-np.tan(np.radians(51.5)) * np.tan(declination))

long_days = day[hours > 16]
print(f"First on day {long_days[0]}, last on day {long_days[-1]}")
print(f"{len(long_days)} days have more than 16 hours")
