"""Exercise 5: paying a little more each month."""


def follow(loan, rate, payment):
    """Return the number of months and the total interest."""
    months = 0
    total_interest = 0
    while loan > 0.005:
        interest = loan * rate
        loan = loan + interest - min(payment, loan + interest)
        total_interest += interest
        months += 1
    return months, total_interest


payment = 300_000 * 0.01 / (1 - 1.01**-36)
usual = follow(300_000, 0.01, payment)
faster = follow(300_000, 0.01, payment + 2000)
print(f"Usual:  {usual[0]} months, {usual[1]:,.0f} interest")
print(f"Faster: {faster[0]} months, {faster[1]:,.0f} interest")
print(f"Saved:  {usual[1] - faster[1]:,.0f}")
