"""Two ways to build a list of squares."""

squares = []
for n in range(1, 9):
    squares.append(n**2)
print(squares)

squares = [n**2 for n in range(1, 9)]
print(squares)

even_squares = [n**2 for n in range(1, 9) if n % 2 == 0]
print(even_squares)
