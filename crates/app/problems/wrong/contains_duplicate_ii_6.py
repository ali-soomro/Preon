# Contains Duplicate II
#
# Return True if the same number is at two different positions that are at most k
# apart. The list can be very long, so comparing every pair is too slow.
#
# [1, 2, 3, 1] and 3 -> True
#
# https://leetcode.com/problems/contains-duplicate-ii
# Press Cmd+B to run the tests, which are in tests/test_contains_duplicate_ii.py.


def nearby_duplicate(a,k):
    w=set()
    for i,x in enumerate(a):
        if x in w: return True
        w.add(x)
        if len(w)>k+1: w.remove(a[i-k-1])
    return False
