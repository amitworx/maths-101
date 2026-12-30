"""Exercise 3: factorials, and the zeros at the end of 25!."""

product = 1
for n in range(1, 7):
    product *= n
print("6! =", product)

product = 1
for n in range(1, 26):
    product *= n

zeros = 0
while product % 10 == 0:
    product //= 10
    zeros += 1
print("Zeros at the end of 25!:", zeros)
