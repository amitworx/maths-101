"""What will a weekend road trip cost each person?"""

# Change these numbers to plan your own trip.
people = 4
distance_km = 280  # one way
km_per_litre = 16
fuel_price = 100  # for one litre
rooms = 2
nights = 2
room_price = 1800  # for one room, one night
food_per_day = 450  # for one person
days = 3

fuel = distance_km * 2 / km_per_litre * fuel_price
stay = rooms * nights * room_price
food = people * days * food_per_day
total = fuel + stay + food

print("Fuel: ", fuel)
print("Stay: ", stay)
print("Food: ", food)
print("Total:", total)
print("Each: ", total / people)
