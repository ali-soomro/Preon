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
