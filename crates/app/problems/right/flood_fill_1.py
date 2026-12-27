# Flood Fill
#
# The image is a grid of colour numbers. Like the paint bucket in a drawing app, start
# at one pixel and recolour it, together with all pixels of the same old colour that
# are connected to it up, down, left or right. Return the image.
#
# https://leetcode.com/problems/flood-fill
# Press Cmd+B to run the tests, which are in tests/test_flood_fill.py.


def flood_fill(image, row, column, color):
    old = image[row][column]
    if old == color:
        return image
    def go(r, c):
        if r < 0 or c < 0 or r >= len(image) or c >= len(image[0]):
            return
        if image[r][c] != old:
            return
        image[r][c] = color
        go(r + 1, c)
        go(r - 1, c)
        go(r, c + 1)
        go(r, c - 1)
    go(row, column)
    return image
