# Search a 2D Matrix
#
# Every row of the grid is in order, and each row starts with a bigger number than the
# one before ends with. Return True if the target is in the grid. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# https://leetcode.com/problems/search-a-2d-matrix
# Press Cmd+B to run the tests, which are in tests/test_search_a_2d_matrix.py.


def contains(g,t):
    from bisect import bisect_left
    for row in g:
        i=bisect_left(row,t)
        if i<len(row) and row[i]==t: return True
    return False
