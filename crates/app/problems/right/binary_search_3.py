# Binary Search
#
# The numbers are in order and all different. Return the target's position, or -1 if
# it isn't there. Halve what's left to search each time, instead of looking at every
# number. Taking a slice counts as looking at everything in it.
#
# [-1, 0, 3, 5, 9, 12] and 9 -> 4
#
# https://leetcode.com/problems/binary-search
# Press Cmd+B to run the tests, which are in tests/test_binary_search.py.


from bisect import bisect_left
def search(numbers, target):
    i = bisect_left(numbers, target)
    return i if i < len(numbers) and numbers[i] == target else -1
