# Search in Rotated Sorted Array
#
# The numbers were in order, and then some from the start were moved to the end: [0,
# 1, 2, 4, 5] could be [4, 5, 0, 1, 2]. They're all different. Return the target's
# position, or -1. Look at as few numbers as you can.
#
# [4, 5, 6, 7, 0, 1, 2] and 0 -> 4
#
# https://leetcode.com/problems/search-in-rotated-sorted-array
# Press Cmd+B to run the tests, which are in tests/test_search_in_rotated_sorted_array.py.


def search(numbers, target):
    n = len(numbers)
    lo, hi = 0, n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if numbers[mid] > numbers[hi]: lo = mid + 1
        else: hi = mid
    k = lo
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if numbers[(mid + k) % n] < target: lo = mid + 1
        else: hi = mid
    i = (lo + k) % n
    return i if numbers[i] == target else -1
