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
    rows = {r for r, row in enumerate(grid) if 0 in row}
    columns = {c for row in grid for c, n in enumerate(row) if n == 0}
    for r, row in enumerate(grid):
        for c in range(len(row)):
            if r in rows or c in columns: row[c] = 0
