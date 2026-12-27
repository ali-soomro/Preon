# Majority Element
#
# One number appears more often than all the others put together. Return it.
#
# [3, 2, 3] -> 3
#
# https://leetcode.com/problems/majority-element
# Press Cmd+B to run the tests, which are in tests/test_majority_element.py.


def majority(numbers):
    return sorted(numbers)[len(numbers) // 2]
