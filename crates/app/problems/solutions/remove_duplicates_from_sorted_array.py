# Remove Duplicates from Sorted Array
#
# The list is in order. Keep each number once, and return how many different ones
# there are. They must be at the start of the same list, still in order. What comes
# after them doesn't matter.
#
# [1, 1, 2] -> 2, and the list starts with [1, 2]
#
# https://leetcode.com/problems/remove-duplicates-from-sorted-array
# Press Cmd+B to run the tests, which are in tests/test_remove_duplicates_from_sorted_array.py.


def remove_duplicates(numbers):
    k = 0
    for n in numbers:
        if not k or numbers[k - 1] != n: numbers[k] = n; k += 1
    return k
