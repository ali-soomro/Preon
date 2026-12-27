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


def search(numbers, target):
    lo, hi = 0, len(numbers) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if numbers[mid] == target:
            return mid
        if numbers[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
