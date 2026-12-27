# Contains Duplicate II
#
# Return True if the same number is at two different positions that are at most k
# apart. The list can be very long, so comparing every pair is too slow.
#
# [1, 2, 3, 1] and 3 -> True
#
# https://leetcode.com/problems/contains-duplicate-ii
# Press Cmd+B to run the tests, which are in tests/test_contains_duplicate_ii.py.


def nearby_duplicate(numbers, k):
    first = {}
    for i, n in enumerate(numbers):
        if i - first.setdefault(n, i) in range(1, k + 1): return True
    return False
