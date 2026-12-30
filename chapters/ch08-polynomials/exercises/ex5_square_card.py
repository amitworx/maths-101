"""Exercise 5: the best box from a square card."""

import numpy as np

for side in (12, 24, 36, 60):
    cuts = np.linspace(0, side / 2, 3001)
    volumes = cuts * (side - 2 * cuts) ** 2
    best = cuts[volumes.argmax()]
    print(f"card {side} cm: cut {best:.2f} cm, which is side ÷ {side / best:.2f}")
