"""A receipt with a discount and tax."""

pens = 12
pen_price = 15
notebooks = 5
notebook_price = 62.5
staplers = 1
stapler_price = 149

subtotal = pens * pen_price + notebooks * notebook_price + staplers * stapler_price
discount = subtotal * 0.10
tax = (subtotal - discount) * 0.18
total = subtotal - discount + tax

line = "-" * 34
print(f"{'Item':<12}{'Qty':>5}{'Price':>8}{'Cost':>9}")
print(line)
print(f"{'Pen':<12}{pens:>5}{pen_price:>8.2f}{pens * pen_price:>9.2f}")
print(
    f"{'Notebook':<12}{notebooks:>5}{notebook_price:>8.2f}{notebooks * notebook_price:>9.2f}"
)
print(
    f"{'Stapler':<12}{staplers:>5}{stapler_price:>8.2f}{staplers * stapler_price:>9.2f}"
)
print(line)
print(f"{'Subtotal':<25}{subtotal:>9.2f}")
print(f"{'Discount 10%':<25}{-discount:>9.2f}")
print(f"{'Tax 18%':<25}{tax:>9.2f}")
print(f"{'Total':<25}{total:>9.2f}")
