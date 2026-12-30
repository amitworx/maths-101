"""Save a picture in two formats."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 300)
plt.figure(figsize=(6, 3))
plt.plot(x, np.sqrt(x))
plt.title("Square roots grow slowly")

folder = Path("pictures")
folder.mkdir(exist_ok=True)
plt.savefig(folder / "roots.png", dpi=200, bbox_inches="tight")
plt.savefig(folder / "roots.svg", bbox_inches="tight")
plt.close()

print(sorted(file.name for file in folder.iterdir()))
