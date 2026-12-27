# Unique Paths II
#
# Go from the top left to the bottom right of the grid, moving only right or down. A
# cell with 1 is blocked, and one with 0 is free. Return the number of different ways,
# which is 0 if the first or last cell is blocked.
#
# https://leetcode.com/problems/unique-paths-ii
# Press Cmd+B to run the tests, which are in tests/test_unique_paths_ii.py.


def count_paths(g):
    if g[0][0]==1: return 0
    C=len(g[0]); d=[0]*C; d[0]=1
    for row in g:
        for c in range(1,C): d[c]=0 if row[c] else d[c]+d[c-1]
    return d[-1]
