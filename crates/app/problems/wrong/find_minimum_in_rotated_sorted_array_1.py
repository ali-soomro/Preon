# Find Minimum in Rotated Sorted Array
#
# A list of different numbers was in order, and then some of them were moved from the
# start to the end, or none. Return the smallest number. Halve what's left to search
# each time, instead of looking at every number. Taking a slice counts as looking at
# everything in it.
#
# [3, 4, 5, 1, 2] -> 1
#
# https://leetcode.com/problems/find-minimum-in-rotated-sorted-array
# Press Cmd+B to run the tests, which are in tests/test_find_minimum_in_rotated_sorted_array.py.


def smallest(numbers):
    first = numbers[0]
    numbers.remove(first)
    if not numbers: return first
    low, high = 0, len(numbers) - 1
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] > numbers[high]: low = middle + 1
        else: high = middle
    return min(first, numbers[low])
