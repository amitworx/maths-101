"""The water in a river from eight measurements."""

import matplotlib.pyplot as plt
import numpy as np

hours = np.array([0, 2, 5, 6, 9, 12, 16, 24])
flow = np.array([4, 9, 31, 38, 29, 18, 9, 5])  # cubic metres per second

widths = np.diff(hours) * 3600  # in seconds
averages = (flow[1:] + flow[:-1]) / 2
water = widths * averages
total = water.sum()

print(f"Total: {total:,.0f} cubic metres")
print("NumPy agrees:", np.isclose(total, np.trapezoid(flow, hours * 3600)))

so_far = np.concatenate([[0], np.cumsum(water)]) / 1e6
plt.figure(figsize=(9, 3.5))
plt.subplot(1, 2, 1)
plt.fill_between(hours, flow, alpha=0.3)
plt.plot(hours, flow, "o-")
plt.title("flow in m³ per second")
plt.xlabel("hour")
plt.grid(alpha=0.4)
plt.subplot(1, 2, 2)
plt.plot(hours, so_far, "o-", color="tab:green")
plt.axhline(1, linestyle=":", color="gray")
plt.title("water so far, in millions of m³")
plt.xlabel("hour")
plt.grid(alpha=0.4)
plt.show()
