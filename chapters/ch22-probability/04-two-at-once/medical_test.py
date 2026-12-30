"""What does a positive test really mean?"""

import numpy as np

rng = np.random.default_rng(seed=9)
people = 1_000_000
ill = rng.random(people) < 0.01
positive = np.where(ill, rng.random(people) < 0.95, rng.random(people) < 0.05)

print(f"ill and positive:     {np.sum(ill & positive):>6,}")
print(f"healthy and positive: {np.sum(~ill & positive):>6,}")
print(f"chance of being ill after a positive test: {ill[positive].mean():.0%}")

exact = 0.01 * 0.95 / (0.01 * 0.95 + 0.99 * 0.05)
print(f"exact: {exact:.1%}")
