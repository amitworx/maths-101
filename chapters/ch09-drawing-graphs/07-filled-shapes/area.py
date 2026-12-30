"""The area of any polygon from its corners."""


def polygon_area(corners):
    """Return the area of a polygon whose sides don't cross each other."""
    total = 0
    for i, (x1, y1) in enumerate(corners):
        x2, y2 = corners[(i + 1) % len(corners)]  # the next corner, or the first
        total += x1 * y2 - x2 * y1
    return abs(total) / 2


print(polygon_area([(0, 0), (6, 0), (6, 4), (0, 4)]))  # a 6 by 4 rectangle
print(polygon_area([(0, 3), (2, 1), (0, -3), (-2, 1)]))  # our kite
