"""How precise is a survey?"""

import numpy as np

rng = np.random.default_rng(seed=12)
truth = 0.42  # the real share of people who like mangoes best

inside = 0
for survey in range(1000):
    answers = rng.random(1000) < truth
    share = answers.mean()
    margin = 2 * answers.std() / np.sqrt(1000)
    if survey < 3:
        print(f"survey {survey + 1}: {share:.1%}, give or take {margin:.1%}")
    if abs(share - truth) < margin:
        inside += 1
print(f"The truth was inside the margin in {inside} of 1,000 surveys")
