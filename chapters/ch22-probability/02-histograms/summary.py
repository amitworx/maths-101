"""Describe data with a few numbers."""

import numpy as np

pay = np.array([28, 30, 31, 33, 34, 35, 36, 38, 41, 400])  # thousands of rupees a month

print("mean:  ", pay.mean())
print("median:", np.median(pay))
print("standard deviation:", pay.std().round(1))
print("without the boss:  ", pay[:-1].mean().round(1), pay[:-1].std().round(1))
print("middle half:", np.percentile(pay, [25, 75]))
