# Sqrt(x)
#
# Return the square root of the number, rounded down. Work it out yourself, without **
# or the math module. It must be quick for very big numbers too.
#
# 8 -> 2, because 2 * 2 is 4 and 3 * 3 is already 9
#
# https://leetcode.com/problems/sqrtx
# Press Cmd+B to run the tests, which are in tests/test_sqrtx.py.


def whole_root(number):
    low, high = 0, number + 1
    while high - low > 1:
        middle = (low + high) // 2
        if middle * middle <= number: low = middle
        else: high = middle
    return low
