"""Rebuild a picture from only a few layers."""

import matplotlib.pyplot as plt
import numpy as np


def landscape(height=300, width=400):
    """Return a picture of a lake at night, with values from 0 to 1."""
    y, x = np.mgrid[0:height, 0:width]
    y, x = y / height, x / width
    picture = 0.15 + 0.35 * y  # the sky gets lighter towards the horizon
    picture += 0.75 * (np.hypot((x - 0.7) * 4 / 3, y - 0.22) < 0.08)  # the moon
    hills = 0.5 - 0.12 * np.sin(5 * x + 1) - 0.05 * np.sin(17 * x)
    picture[y > hills] = 0.08
    lake = y > 0.66
    shine = np.exp(-(((x - 0.7) / 0.07) ** 2)) * (0.5 + 0.5 * np.sin(160 * y**2))
    picture[lake] = (0.2 + 0.6 * shine)[lake]
    return picture.clip(0, 1)


def shrink(picture, layers):
    """Rebuild a picture from its most important layers."""
    U, s, Vt = np.linalg.svd(picture, full_matrices=False)
    return U[:, :layers] @ np.diag(s[:layers]) @ Vt[:layers]


picture = landscape()
rows, columns = picture.shape
plt.figure(figsize=(10, 5.6))
for place, layers in enumerate([1, 3, 8, 20, 50, 300], start=1):
    kept = layers * (rows + columns + 1) / (rows * columns)
    plt.subplot(2, 3, place)
    plt.imshow(shrink(picture, layers), cmap="gray", vmin=0, vmax=1)
    plt.title(
        f"layers: {layers}, numbers kept: {kept:.0%}" if layers < 300 else "original"
    )
    plt.axis("off")
plt.show()
