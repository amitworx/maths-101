"""Dividing complex numbers step by step."""

top = 7 + 4j
bottom = 1 + 2j

new_top = top * bottom.conjugate()
new_bottom = (bottom * bottom.conjugate()).real
print(new_top, "over", new_bottom)
print(complex(new_top.real / new_bottom, new_top.imag / new_bottom))
print(top / bottom)
