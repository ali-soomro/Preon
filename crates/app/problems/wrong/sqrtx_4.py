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
    if n==0: return 0
    r=float(n)
    for _ in range(200): r=(r+n/r)/2
    return int(r)
