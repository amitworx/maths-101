"""Check that Python and the book's three maths libraries are ready."""

import platform

import matplotlib
import numpy
import sympy

print("Python    ", platform.python_version())
print("NumPy     ", numpy.__version__)
print("SymPy     ", sympy.__version__)
print("Matplotlib", matplotlib.__version__)
print("Everything is ready.")
