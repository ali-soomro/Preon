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
    from bisect import bisect_left
    extra = (1 << len(numbers).bit_length()) - len(numbers)
    numbers.extend([float('inf')] * extra)
    found = bisect_left(numbers, target)
    del numbers[-extra:]
    return found
