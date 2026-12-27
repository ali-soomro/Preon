# Sqrt(x)
#
# Return the square root of the number, rounded down. Work it out yourself, without **
# or the math module. It must be quick for very big numbers too.
#
# 8 -> 2, because 2 * 2 is 4 and 3 * 3 is already 9
#
# https://leetcode.com/problems/sqrtx
# Press Cmd+B to run the tests, which are in tests/test_sqrtx.py.


def whole_root(n):
    r=0
    while (r+1)*(r+1)<=n: r+=1
    return r
