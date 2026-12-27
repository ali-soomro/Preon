# Set Matrix Zeroes
#
# Wherever there's a 0 in the grid, make its whole row and column 0. Only the zeros
# that were there from the start count. Change the grid itself, without returning
# anything.
#
# [[1, 0], [1, 1]] becomes [[0, 0], [1, 0]]
#
# https://leetcode.com/problems/set-matrix-zeroes
# Press Cmd+B to run the tests, which are in tests/test_set_matrix_zeroes.py.


def spread_zeros(grid):
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 0:
                for i in range(len(grid)): grid[i][c] = 0
                for i in range(len(grid[0])): grid[r][i] = 0
