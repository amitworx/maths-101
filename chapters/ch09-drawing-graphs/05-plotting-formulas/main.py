"""Let SymPy draw the curves."""

import matplotlib.pyplot as plt
import sympy as sp

x = sp.symbols("x")
p = sp.plot(x**2 - 3, 2 * x, (x, -3, 4), show=False, legend=True)
p[0].line_color = "tab:blue"
p[1].line_color = "tab:orange"
p.show()
plt.show()
