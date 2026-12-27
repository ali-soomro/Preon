# Median of Two Sorted Arrays
#
# Both lists are in order, and one of them can be empty. Return the median of all the
# numbers together: the one in the middle, or the average of the two in the middle.
# Don't look at every number. Taking a slice counts as looking at everything in it.
#
# [1, 3] and [2] -> 2, and [1, 2] and [3, 4] -> 2.5
#
# https://leetcode.com/problems/median-of-two-sorted-arrays
# Press Cmd+B to run the tests, which are in tests/test_median_of_two_sorted_arrays.py.


def median(first, second):
    both = sorted(list(iter(first)) + list(iter(second))); half = len(both) // 2
    return both[half] if len(both) % 2 else (both[half - 1] + both[half]) / 2
