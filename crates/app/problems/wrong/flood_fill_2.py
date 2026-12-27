# Flood Fill
#
# The image is a grid of colour numbers. Like the paint bucket in a drawing app, start
# at one pixel and recolour it, together with all pixels of the same old colour that
# are connected to it up, down, left or right. Return the image.
#
# https://leetcode.com/problems/flood-fill
# Press Cmd+B to run the tests, which are in tests/test_flood_fill.py.


def flood_fill(image, row, column, color):
    x, y = row, column
    old = image[y][x]
    if old == color:
        return image
    todo = [(x, y)]
    while todo:
        x, y = todo.pop()
        if 0 <= y < len(image) and 0 <= x < len(image[0]) and image[y][x] == old:
            image[y][x] = color
            todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
    return image
