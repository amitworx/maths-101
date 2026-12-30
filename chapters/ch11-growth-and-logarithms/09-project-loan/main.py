"""Follow a loan until it's paid back."""

import matplotlib.pyplot as plt
import numpy as np


def monthly_payment(loan, yearly_percent, months):
    """Return the fixed payment that clears a loan in this many months."""
    rate = yearly_percent / 100 / 12
    return loan * rate / (1 - (1 + rate) ** -months)


def follow_loan(loan, yearly_percent, months):
    """Return the interest paid each month and the balance after each payment."""
    rate = yearly_percent / 100 / 12
    payment = monthly_payment(loan, yearly_percent, months)
    interest = np.zeros(months)
    balance = np.zeros(months)
    owed = loan
    for month in range(months):
        interest[month] = owed * rate
        owed = owed + interest[month] - payment
        balance[month] = owed
    return interest, balance


loan, percent, months = 300_000, 12, 36
payment = monthly_payment(loan, percent, months)
interest, balance = follow_loan(loan, percent, months)

print(f"Monthly payment: {payment:,.2f}")
print(f"First month's interest: {interest[0]:,.2f}")
print(f"Last month's interest:  {interest[-1]:,.2f}")
print(f"Total interest: {interest.sum():,.2f}")
print(f"Owed at the end: {abs(balance[-1]):.2f}")

month = np.arange(1, months + 1)
plt.bar(month, interest, label="interest")
plt.bar(month, payment - interest, bottom=interest, label="paying back the loan")
plt.xlabel("Month")
plt.ylabel("Rupees")
plt.legend(loc="lower right")
plt.show()
