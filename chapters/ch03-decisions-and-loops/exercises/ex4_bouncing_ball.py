"""Exercise 4: a ball that loses height with every bounce."""

height_cm = 200
bounces = 0
while height_cm >= 1:
    height_cm *= 0.6
    bounces += 1
print(f"Bounce {bounces} rises {height_cm:.2f} cm")
