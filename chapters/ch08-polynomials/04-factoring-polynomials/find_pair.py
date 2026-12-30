"""Find two numbers with a given sum and product."""


def find_pair(total, product):
    """Return two whole numbers with this sum and this product, or None."""
    for a in range(-abs(product), abs(product) + 1):
        b = total - a
        if a <= b and a * b == product:
            return a, b
    return None


print(find_pair(8, 15))  # x² + 8x + 15
print(find_pair(-1, -12))  # x² - x - 12
print(find_pair(1, 1))  # x² + x + 1
