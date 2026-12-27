# Majority Element
#
# One number appears more often than all the others put together. Return it.
#
# [3, 2, 3] -> 3
#
# https://leetcode.com/problems/majority-element
# Press Cmd+B to run the tests, which are in tests/test_majority_element.py.


def majority(numbers):
    best, count = None, 0
    for n in numbers:
        if not best or count == 0:
            best, count = n, 1
        elif n == best:
            count += 1
        else:
            count -= 1
    return best
