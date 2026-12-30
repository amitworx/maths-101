"""Adding, changing and removing items."""

scores = [12, 7, 15]

scores.append(9)  # add one at the end
scores[1] = 8  # correct the second score
print(scores)

scores.sort()
print(scores)

scores.remove(15)
print(scores, 15 in scores)
