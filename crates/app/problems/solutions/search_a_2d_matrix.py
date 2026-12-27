# Search a 2D Matrix
#
# Every row of the grid is in order, and each row starts with a bigger number than the
# one before ends with. Return True if the target is in the grid. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# https://leetcode.com/problems/search-a-2d-matrix
# Press Cmd+B to run the tests, which are in tests/test_search_a_2d_matrix.py.


def contains(grid, target):
    width = len(grid[0]); low, high = 0, len(grid) * width - 1
    while low <= high:
        middle = (low + high) // 2; n = grid[middle // width][middle % width]
        if n == target: return True
        if n < target: low = middle + 1
        else: high = middle - 1
    return False
