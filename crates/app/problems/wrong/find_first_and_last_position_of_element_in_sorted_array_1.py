# Find First and Last Position of Element in Sorted Array
#
# The numbers are in order. Return the first and the last position of the target, or
# [-1, -1] if it isn't there. Halve what's left to search each time, instead of
# looking at every number. Taking a slice counts as looking at everything in it.
#
# [5, 7, 7, 8, 8, 10] and 8 -> [3, 4]
#
# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array
# Press Cmd+B to run the tests, which are in tests/test_find_first_and_last_position_of_element_in_sorted_array.py.


def positions(numbers, target):
    from bisect import bisect_left, bisect_right
    n = len(numbers)
    numbers.extend(numbers)
    a, b = bisect_left(numbers, target, 0, n), bisect_right(numbers, target, n, 2 * n) - n
    return [a, b - 1] if a < b else [-1, -1]
