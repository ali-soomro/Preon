# Flood Fill
#
# The image is a grid of colour numbers. Like the paint bucket in a drawing app, start
# at one pixel and recolour it, together with all pixels of the same old colour that
# are connected to it up, down, left or right. Return the image.
#
# https://leetcode.com/problems/flood-fill
# Press Cmd+B to run the tests.


def flood_fill(image, row, column, color):
    old, waiting = image[row][column], [(row, column)]
    if old == color: return image
    while waiting:
        r, c = waiting.pop()
        if 0 <= r < len(image) and 0 <= c < len(image[0]) and image[r][c] == old:
            image[r][c] = color
            waiting += [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]
    return image


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2)) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]


def test_already_that_color():
    assert plain(flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0)) == [[0, 0, 0], [0, 0, 0]]


def test_corners_dont_connect():
    assert plain(flood_fill([[1, 0], [0, 1]], 0, 0, 5)) == [[5, 0], [0, 1]]


def test_one_pixel():
    assert plain(flood_fill([[3]], 0, 0, 4)) == [[4]]


def test_around_a_wall():
    assert plain(flood_fill([[1, 0, 1], [1, 0, 1], [1, 1, 1]], 0, 0, 7)) == [[7, 0, 7], [7, 0, 7], [7, 7, 7]]


def test_wide_picture():
    assert plain(flood_fill([[1, 1, 1, 1], [0, 0, 0, 1]], 1, 3, 2)) == [[2, 2, 2, 2], [0, 0, 0, 2]]
