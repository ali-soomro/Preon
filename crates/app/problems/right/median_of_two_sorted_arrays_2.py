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
    count = len(first) + len(second)
    first.append(float("inf")); second.append(float("inf"))
    half = (count + 1) // 2
    low, high = 0, min(half, len(first) - 1)
    while low < high:
        i = (low + high) // 2
        if first[i] < second[half - i - 1]: low = i + 1
        else: high = i
    i, j = low, half - low
    left = max([first[i - 1]] * (i > 0) + [second[j - 1]] * (j > 0))
    return left if count % 2 else (left + min(first[i], second[j])) / 2
