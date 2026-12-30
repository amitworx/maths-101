"""Recommend a film from the ratings of similar people."""

import numpy as np

films = [
    "Space Race",
    "Robot Dawn",
    "Wedding Bells",
    "Love in Goa",
    "Moon Base",
    "Two Hearts",
]
ratings = {
    "Meera": [5, 4, 1, 0, 0, 2],
    "Arjun": [4, 5, 2, 1, 5, 1],
    "Fatima": [1, 2, 5, 4, 1, 5],
    "Tom": [2, 0, 4, 5, 1, 4],
    "Lin": [5, 5, 1, 2, 4, 0],
}


def similarity(a, b):
    """Return how alike two people's tastes are, from -1 to 1."""
    both = (a > 0) & (b > 0)  # only films that both have seen
    a, b = a[both] - 3, b[both] - 3  # 3 is neutral: likes are above 0
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))


people = {name: np.array(r) for name, r in ratings.items()}
me = people["Meera"]
weights = {name: similarity(me, r) for name, r in people.items() if name != "Meera"}
for name, weight in weights.items():
    print(f"{name:<7} {weight:5.2f}")

print()
for column, film in enumerate(films):
    if me[column] > 0:
        continue
    votes = [
        (weights[n], people[n][column] - 3) for n in weights if people[n][column] > 0
    ]
    score = sum(w * v for w, v in votes) / sum(abs(w) for w, _ in votes)
    print(f"{film}: {3 + score:.1f} out of 5")
