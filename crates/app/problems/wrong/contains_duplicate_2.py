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
    seen = [False] * (max(numbers) + 1)
    for n in numbers:
        if seen[n]:
            return True
        seen[n] = True
    return False
