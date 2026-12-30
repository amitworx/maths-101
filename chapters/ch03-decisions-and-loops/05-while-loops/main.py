"""How long until savings double?"""

balance = 10_000
years = 0

while balance < 20_000:
    balance *= 1.07
    years += 1

print(f"{years} years, with {balance:.2f} rupees")
