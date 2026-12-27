# Remove Element
#
# Remove every copy of the value from the list, and return how many numbers are left.
# The ones that are left must be at the start of the same list, in any order. What
# comes after them doesn't matter.
#
# [3, 2, 2, 3] without 3 -> 2, and the list starts with [2, 2]
#
# https://leetcode.com/problems/remove-element
# Press Cmd+B to run the tests, which are in tests/test_remove_element.py.


def remove_element(numbers, value):
    k = 0
    for n in numbers:
        if n != value: numbers[k] = n; k += 1
    return k - len(numbers) if k < len(numbers) else k
