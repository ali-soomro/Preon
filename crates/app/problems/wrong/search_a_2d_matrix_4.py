# Search a 2D Matrix
#
# Every row of the grid is in order, and each row starts with a bigger number than the
# one before ends with. Return True if the target is in the grid. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# https://leetcode.com/problems/search-a-2d-matrix
# Press Cmd+B to run the tests, which are in tests/test_search_a_2d_matrix.py.


def contains(g,t):
    rows=len(g); lo,hi=0,rows*len(g[0])-1
    while lo<=hi:
        mid=(lo+hi)//2; v=g[mid//rows][mid%rows]
        if v==t: return True
        if v<t: lo=mid+1
        else: hi=mid-1
    return False
