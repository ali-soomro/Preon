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
    low, high = 0, len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        if numbers[middle] == target: return middle
        if numbers[middle] < target: low = middle + 1
        else: high = middle - 1
    return -1
