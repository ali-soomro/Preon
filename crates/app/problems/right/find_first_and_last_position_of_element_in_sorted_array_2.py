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


def positions(a,t):
    from bisect import bisect_left,bisect_right
    i=bisect_left(a,t); j=bisect_right(a,t)
    return [i,j-1] if i<j else [-1,-1]
