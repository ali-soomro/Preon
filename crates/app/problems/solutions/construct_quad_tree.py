# Construct Quad Tree
#
# The grid is square, holds only 0 and 1, and its size is 1, 2, 4, 8 and so on.
# Describe it as a tree. If all cells are the same, it's a single leaf: is_leaf is
# True and val is the number in the cells. Otherwise split the grid into quarters:
# is_leaf is False, val can be anything, and the four quarters are described in the
# same way. Return the root.
#
# https://leetcode.com/problems/construct-quad-tree
# Press Cmd+B to run the tests.


class Node:
    def __init__(self, val, is_leaf, top_left=None, top_right=None, bottom_left=None, bottom_right=None):
        self.val = val
        self.is_leaf = is_leaf
        self.top_left = top_left
        self.top_right = top_right
        self.bottom_left = bottom_left
        self.bottom_right = bottom_right


def build(grid):
    size = len(grid); half = size // 2
    if all(n == grid[0][0] for row in grid for n in row): return Node(grid[0][0], True)
    part = lambda r, c: build([row[c:c + half] for row in grid[r:r + half]])
    return Node(1, False, part(0, 0), part(0, half), part(half, 0), part(half, half))


# ---- Tests ----


def shape(node):
    # A leaf is just its number, and anything else is a list of its four quarters.
    if node.is_leaf:
        return int(node.val)
    return [shape(part) for part in (node.top_left, node.top_right, node.bottom_left, node.bottom_right)]


def plain(answer):
    # Lists and tuples are equally fine.
    return [plain(item) for item in answer] if isinstance(answer, (list, tuple)) else answer


def test_example():
    assert plain(shape(build([[0, 1], [1, 0]]))) == [0, 1, 1, 0]


def test_all_the_same():
    assert shape(build([[1, 1], [1, 1]])) == 1


def test_one_cell():
    assert shape(build([[0]])) == 0


def test_one_quarter_is_mixed():
    assert plain(shape(build([[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]))) == [1, 0, 0, [1, 0, 0, 1]]


def test_eight_by_eight():
    assert plain(shape(build([[1, 1, 1, 1, 0, 0, 0, 0]] * 2 + [[1] * 8] * 2 + [[1, 1, 1, 1, 0, 0, 0, 0]] * 4))) == [1, [0, 0, 1, 1], 1, 0]


def test_only_one_corner_is_mixed():
    assert plain(shape(build([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 0], [1, 1, 0, 1]]))) == [1, 1, 1, [1, 0, 0, 1]]
