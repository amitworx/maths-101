"""How many layers are enough?"""

import numpy as np

rng = np.random.default_rng(seed=4)
y, x = np.mgrid[0:200, 0:200] / 200
smooth = np.sin(6 * x * y) + x
pictures = {
    "smooth shades": smooth,
    "tilted edge": (x + 0.4 * y > 0.7) * 1.0,
    "pure noise": rng.random((200, 200)),
}

for name, picture in pictures.items():
    s = np.linalg.svd(picture, compute_uv=False)
    share = np.cumsum(s**2) / np.sum(s**2)
    print(f"{name:<14} needs {np.argmax(share > 0.999) + 1} of 200 layers for 99.9%")
