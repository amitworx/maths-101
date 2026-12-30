"""How much of the wind helps the cyclist?"""

import numpy as np

road = np.array([4, 3])
wind = np.array([10, -2])  # km/h east and north

direction = road / np.linalg.norm(road)
helps = wind @ direction
along = helps * direction
sideways = wind - along

print(f"The wind pushes you along at {helps:.1f} km/h")
print("along the road:", along.round(2), " sideways:", sideways.round(2))
print("right angle?", np.isclose(along @ sideways, 0))
