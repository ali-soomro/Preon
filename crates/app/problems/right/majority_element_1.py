# Majority Element
#
# One number appears more often than all the others put together. Return it.
#
# [3, 2, 3] -> 3
#
# https://leetcode.com/problems/majority-element
# Press Cmd+B to run the tests, which are in tests/test_majority_element.py.


def majority(numbers):
    count, best = 0, None
    for n in numbers:
        if count == 0:
            best = n
        if n == best:
            count += 1
        else:
            count -= 1
    return best
