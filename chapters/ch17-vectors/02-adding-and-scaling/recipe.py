"""A meal is a combination of vectors."""

import numpy as np

#                 calories, protein, carbohydrate, fat   (per 100 g)
rice = np.array([130, 2.7, 28, 0.3])
dal = np.array([116, 9.0, 20, 0.4])
paneer = np.array([296, 19.0, 4, 23.0])

meal = 2 * rice + 1.5 * dal + 0.5 * paneer
print(meal.round(1))
