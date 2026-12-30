"""Does a coin remember its last five tosses?"""

import numpy as np

rng = np.random.default_rng(seed=1)
heads = rng.random(1_000_000) < 0.5

five_heads = heads[:-5] & heads[1:-4] & heads[2:-3] & heads[3:-2] & heads[4:-1]
next_toss = heads[5:][five_heads]
print(f"Five heads in a row happened {five_heads.sum():,} times")
print(f"The next toss was heads in {next_toss.mean():.1%} of them")
