# Contains Duplicate
#
# Return True if any number is in the list more than once. It must be quick for long
# lists too.
#
# [1, 2, 3, 1] -> True
#
# https://leetcode.com/problems/contains-duplicate
# Press Cmd+B to run the tests, which are in tests/test_contains_duplicate.py.


def has_duplicate(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]: return True
    return False
