"""Hours of daylight through the year."""

import matplotlib.pyplot as plt
import numpy as np


def daylight(latitude, day):
    """Return the hours of daylight, for a day of the year from 1 to 365."""
    declination = np.radians(-23.44 * np.cos(2 * np.pi * (day + 10) / 365))
    inside = -np.tan(np.radians(latitude)) * np.tan(declination)
    inside = np.clip(inside, -1, 1)  # the sun may stay up, or down, all day
    return 24 / np.pi * np.arccos(inside)


cities = {"Kochi": 9.9, "Delhi": 28.6, "London": 51.5, "Tromsø": 69.6, "Sydney": -33.9}
day = np.arange(1, 366)

for city, latitude in cities.items():
    hours = daylight(latitude, day)
    plt.plot(day, hours, label=city)
    print(f"{city:<7} shortest {hours.min():4.1f} h, longest {hours.max():4.1f} h")

plt.xlabel("Day of the year")
plt.ylabel("Hours of daylight")
plt.yticks(range(0, 25, 4))
plt.legend()
plt.grid(alpha=0.4)
plt.show()
