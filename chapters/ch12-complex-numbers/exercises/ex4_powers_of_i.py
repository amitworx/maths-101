"""Exercise 4: the powers of i repeat."""

names = ["1", "i", "-1", "-i"]
print([names[power % 4] for power in range(12)])
print("i to the power 2027 is", names[2027 % 4])
print((1j**3).imag)  # power 3 is -i, as the pattern says
