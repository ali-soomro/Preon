# 01 Matrix
#
# The grid contains only 0 and 1, with at least one 0. Return a grid of the same size
# that says how many steps each cell is from the nearest 0. A step goes up, down, left
# or right. The grid can be big, so searching from every cell is too slow.
#
# [[0, 0, 0], [0, 1, 0], [1, 1, 1]] -> [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
#
# https://leetcode.com/problems/01-matrix
# Press Cmd+B to run the tests, which are in tests/test_zero_one_matrix.py.


def distances(grid):
    R, C = len(grid), len(grid[0])
    d = [[None if x else 0 for x in row] for row in grid]; k = 0; more = True
    while more:
        more = False
        for r in range(R):
            for c in range(C):
                if d[r][c] is None and (r and d[r-1][c] == k or c and d[r][c-1] == k or r + 1 < R and d[r+1][c] == k or c + 1 < C and d[r][c+1] == k):
                    d[r][c] = k + 1; more = True
        k += 1
    return d
