"""Close enough to 500 grams?"""

weight = 494.2
error = abs(weight - 500)

if error <= 5:
    print("Accept")
else:
    print(f"Reject: off by {error:.1f} g")
