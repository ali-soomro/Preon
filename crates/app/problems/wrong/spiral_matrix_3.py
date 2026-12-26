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


def spiral(g):
    t, b, l, r, out = 0, len(g) - 1, 0, len(g[0]) - 1, []
    while t <= b and l <= r:
        out += [g[t][c] for c in range(l, r + 1)]
        out += [g[i][r] for i in range(t + 1, b + 1)]
        if l < r:
            out += [g[b][c] for c in range(r - 1, l - 1, -1)]
            out += [g[i][l] for i in range(b - 1, t, -1)]
        t += 1; b -= 1; l += 1; r -= 1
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
