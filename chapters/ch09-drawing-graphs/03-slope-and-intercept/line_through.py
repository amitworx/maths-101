"""Find the line through two points."""


def line_through(x1, y1, x2, y2):
    """Return the slope and the intercept of the line through two points."""
    slope = (y2 - y1) / (x2 - x1)
    intercept = y1 - slope * x1
    return slope, intercept


m, b = line_through(2, 86, 7, 176)
print(f"y = {m:g}x + {b:g}")
