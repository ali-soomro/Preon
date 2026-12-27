# Construct Quad Tree
#
# The grid is square, holds only 0 and 1, and its size is 1, 2, 4, 8 and so on.
# Describe it as a tree. If all cells are the same, it's a single leaf: is_leaf is
# True and val is the number in the cells. Otherwise split the grid into quarters:
# is_leaf is False, val can be anything, and the four quarters are described in the
# same way. Return the root.
#
# https://leetcode.com/problems/construct-quad-tree
# Press Cmd+B to run the tests, which are in tests/test_construct_quad_tree.py.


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
    return Node(1, False, part(0, 0), part(half, 0), part(0, half), part(half, half))
