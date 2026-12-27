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


def spread_zeros(g):
    R,C=len(g),len(g[0])
    for r in range(R):
        for c in range(C):
            if g[r][c]==0: g[r][0]=0; g[0][c]=0
    for r in range(1,R):
        for c in range(1,C):
            if g[r][0]==0 or g[0][c]==0: g[r][c]=0
    if g[0][0]==0:
        for c in range(C): g[0][c]=0
        for r in range(R): g[r][0]=0
