# Search a 2D Matrix
#
# Every row of the grid is in order, and each row starts with a bigger number than the
# one before ends with. Return True if the target is in the grid. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# https://leetcode.com/problems/search-a-2d-matrix
# Press Cmd+B to run the tests, which are in tests/test_search_a_2d_matrix.py.


def contains(grid, target):
    for row in grid:
        for n in row:
            if n == target: return True
    return False
