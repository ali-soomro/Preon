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
    if len(first) > len(second): first, second = second, first
    count = len(first) + len(second); half = (count + 1) // 2; low, high = 0, len(first)
    while True:
        i = (low + high) // 2; j = half - i
        a = first[i - 1] if i else float("-inf"); b = first[i] if i < len(first) else float("inf")
        c = second[j - 1] if j else float("-inf"); d = second[j] if j < len(second) else float("inf")
        if a > d: high = i - 1
        elif c > b: low = i + 1
        else: return max(a, c) if count % 2 else (max(a, c) + min(b, d)) / 2
