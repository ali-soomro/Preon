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
            if g[r][c]==0:
                for i in range(R):
                    if g[i][c]!=0: g[i][c]=-1
                for j in range(C):
                    if g[r][j]!=0: g[r][j]=-1
    for r in range(R):
        for c in range(C):
            if g[r][c]==-1: g[r][c]=0
