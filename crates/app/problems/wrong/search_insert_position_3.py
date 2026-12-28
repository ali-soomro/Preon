# Search Insert Position
#
# The numbers are in order and all different. Return the target's position, or the
# position where it would have to go to keep them in order. Halve what's left to
# search each time, instead of looking at every number. Taking a slice counts as
# looking at everything in it.
#
# [1, 3, 5, 6] and 2 -> 1
#
# https://leetcode.com/problems/search-insert-position
# Press Cmd+B to run the tests, which are in tests/test_search_insert_position.py.


def insert_position(numbers, target):
    low, high = 0, len(numbers) - 1
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < target: low = middle + 1
        else: high = middle
    return low
