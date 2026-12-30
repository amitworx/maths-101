"""An input with a default value."""


def add_tax(price, rate=18):
    """Return the price with tax added. The rate is a percentage."""
    return price * (100 + rate) / 100


print(add_tax(500))
print(add_tax(500, rate=5))
