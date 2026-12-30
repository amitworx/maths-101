"""More questions about the river."""

import numpy as np

hours = np.array([0, 2, 5, 6, 9, 12, 16, 24])
flow = np.array([4, 9, 31, 38, 29, 18, 9, 5])

minute = np.arange(0, 24 * 60 + 1)  # every minute of the day
fine_flow = np.interp(minute / 60, hours, flow)
so_far = np.cumsum(fine_flow) * 60

full = minute[np.argmax(so_far >= 1_000_000)]
print(f"The reservoir is full after {full // 60} h {full % 60} min")
print(f"Average flow: {so_far[-1] / (24 * 3600):.1f} m³ per second")
print(f"Hours above 20 m³/s: {np.mean(fine_flow > 20) * 24:.1f}")
