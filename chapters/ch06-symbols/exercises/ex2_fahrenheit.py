"""Exercise 2: Celsius to Fahrenheit."""

import sympy as sp

celsius = sp.symbols("C")
fahrenheit = 9 * celsius / 5 + 32
for value in (0, 37, -40):
    print(f"{value}°C is {float(fahrenheit.subs(celsius, value)):.1f}°F")
