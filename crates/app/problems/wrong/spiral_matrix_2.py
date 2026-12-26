# Spiral Matrix
#
# Read the grid in a spiral, starting at the top left: along the top, down the right
# side, back along the bottom, up the left side, and so on inwards. Return the values
# in that order.
#
# [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
#
# https://leetcode.com/problems/spiral-matrix
# Press Cmd+B to run the tests.


def spiral(grid):
    out = []
    r = c = 0; dr, dc = 0, 1
    for _ in range(len(grid) * len(grid[0])):
        out.append(grid[r][c]); grid[r][c] = 0
        a, b = r + dr, c + dc
        if not (0 <= a < len(grid) and 0 <= b < len(grid[0])) or grid[a][b] == 0:
            dr, dc = dc, -dr
            a, b = r + dr, c + dc
        r, c = a, b
    return out


# ---- Tests ----


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(spiral([[1, 2, 3], [4, 5, 6], [7, 8, 9]])) == [1, 2, 3, 6, 9, 8, 7, 4, 5]


def test_wide():
    assert plain(spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])) == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]


def test_one_row():
    assert plain(spiral([[1, 2, 3]])) == [1, 2, 3]


def test_one_column():
    assert plain(spiral([[1], [2], [3]])) == [1, 2, 3]


def test_tall():
    assert plain(spiral([[1, 2], [3, 4], [5, 6]])) == [1, 2, 4, 6, 5, 3]


def test_one_cell():
    assert plain(spiral([[7]])) == [7]


def test_equal_numbers():
    assert plain(spiral([[0, 0, 1], [1, 0, 0]])) == [0, 0, 1, 0, 0, 1]


def test_four_by_four():
    assert plain(spiral([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]])) == [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
