"""Exercise 5: the project's trip with five people, three rooms and tolls."""

people = 5
rooms = 3
tolls = 340  # for the whole trip

fuel = 280 * 2 / 16 * 100
stay = rooms * 2 * 1800
food = people * 3 * 450
total = fuel + stay + food + tolls

print("Total:", total)
print("Each: ", total / people)
