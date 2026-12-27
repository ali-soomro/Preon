# Plus One
#
# The list holds the digits of a number. Return the digits of the number that's one
# bigger.
#
# [1, 2, 9] -> [1, 3, 0]
#
# https://leetcode.com/problems/plus-one
# Press Cmd+B to run the tests, which are in tests/test_plus_one.py.


def add_one(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9: digits[i] += 1; return digits
        digits[i] = 0
    return [1] + digits
