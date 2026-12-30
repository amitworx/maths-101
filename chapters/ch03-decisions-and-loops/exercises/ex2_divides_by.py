"""Exercise 2: multiples of 3, of 5, or of both."""

for n in range(1, 21):
    if n % 3 == 0 and n % 5 == 0:
        print(n, "divides by both")
    elif n % 3 == 0:
        print(n, "divides by 3")
    elif n % 5 == 0:
        print(n, "divides by 5")
    else:
        print(n)
