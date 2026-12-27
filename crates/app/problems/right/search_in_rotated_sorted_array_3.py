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
    lo, hi = 0, len(numbers) - 1
    while lo <= hi:
        m = (lo + hi) // 2; a, x, b = numbers[lo], numbers[m], numbers[hi]
        if x == target: return m
        if a <= x:
            if a <= target < x: hi = m - 1
            else: lo = m + 1
        elif x < target <= b: lo = m + 1
        else: hi = m - 1
    return -1
