"""Exercise 5: where do the shoppers settle?"""

import numpy as np

move = np.array([[0.9, 0.2], [0.1, 0.8]])  # columns: from A, from B
share = np.array([1.0, 0.0])
for week in range(1, 31):
    share = move @ share
    if week in (1, 2, 5, 10, 30):
        print(f"week {week:>2}: A {share[0]:.3f}, B {share[1]:.3f}")
