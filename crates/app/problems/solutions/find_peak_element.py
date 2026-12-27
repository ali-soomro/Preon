# Find Peak Element
#
# A peak is a number that's bigger than those next to it. The first and last number
# only need to be bigger than their one neighbour. Neighbours are never equal. Return
# the position of a peak. If there are several, any one is fine. Don't look at every
# number. Taking a slice counts as looking at everything in it.
#
# [1, 2, 3, 1] -> 2
#
# https://leetcode.com/problems/find-peak-element
# Press Cmd+B to run the tests, which are in tests/test_find_peak_element.py.


def find_peak(numbers):
    low, high = 0, len(numbers) - 1
    while low < high:
        middle = (low + high) // 2
        if numbers[middle] < numbers[middle + 1]: low = middle + 1
        else: high = middle
    return low
