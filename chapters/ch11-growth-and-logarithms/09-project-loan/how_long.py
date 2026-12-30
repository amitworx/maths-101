"""A longer loan costs less a month and more in total."""


def monthly_payment(loan, yearly_percent, months):
    """Return the fixed payment that clears a loan in this many months."""
    rate = yearly_percent / 100 / 12
    return loan * rate / (1 - (1 + rate) ** -months)


for years in (1, 3, 5, 7):
    payment = monthly_payment(300_000, 12, 12 * years)
    extra = payment * 12 * years - 300_000
    print(f"{years} years: {payment:>9,.0f} a month, {extra:>8,.0f} interest in total")
