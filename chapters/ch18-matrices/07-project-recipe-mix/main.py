"""Find the amounts for a balanced meal."""

import numpy as np

foods = ["rice", "dal", "paneer"]
#                    rice  dal   paneer   (per 100 g)
nutrition = np.array(
    [
        [130, 116, 296],  # calories
        [2.7, 9.0, 19.0],  # protein in g
        [28, 20, 4],  # carbohydrate in g
    ]
)
vegetables = np.array([50, 2, 10])  # 100 g of mixed vegetables
target = np.array([660, 32, 98])

amounts = np.linalg.solve(nutrition, target - vegetables)
for food, amount in zip(foods, amounts, strict=True):
    print(f"{food:<7} {100 * amount:4.0f} g")
print("Check:", (nutrition @ amounts + vegetables).round(1))
