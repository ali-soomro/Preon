# Spiral Matrix
#
# Read the grid in a spiral, starting at the top left: along the top, down the right
# side, back along the bottom, up the left side, and so on inwards. Return the values
# in that order.
#
# [[1, 2, 3], [4, 5, 6], [7, 8, 9]] -> [1, 2, 3, 6, 9, 8, 7, 4, 5]
#
# https://leetcode.com/problems/spiral-matrix
# Press Cmd+B to run the tests, which are in tests/test_spiral_matrix.py.


def spiral(grid):
    answer, grid = [], [list(r) for r in grid]
    while grid:
        answer += grid.pop(0)
        grid = [list(r) for r in zip(*grid)][::-1]
    return answer
