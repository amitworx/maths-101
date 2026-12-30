"""Turning an expression into a function."""

import numpy as np
import sympy as sp

k = sp.symbols("k")
fare = 50 + 18 * k

fare_for = sp.lambdify(k, fare)
print(fare_for(np.array([1, 5, 10, 25])))
