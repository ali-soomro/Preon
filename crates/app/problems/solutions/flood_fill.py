# Flood Fill
#
# The image is a grid of colour numbers. Like the paint bucket in a drawing app, start
# at one pixel and recolour it, together with all pixels of the same old colour that
# are connected to it up, down, left or right. Return the image.
#
# https://leetcode.com/problems/flood-fill
# Press Cmd+B to run the tests, which are in tests/test_flood_fill.py.


def flood_fill(image, row, column, color):
    old, waiting = image[row][column], [(row, column)]
    if old == color: return image
    while waiting:
        r, c = waiting.pop()
        if 0 <= r < len(image) and 0 <= c < len(image[0]) and image[r][c] == old:
            image[r][c] = color
            waiting += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
    return image
