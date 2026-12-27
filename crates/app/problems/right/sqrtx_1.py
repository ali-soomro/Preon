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
    lo,hi=0,n//2+1
    while lo<hi:
        m=(lo+hi)//2
        if m*m==n: return m
        if m*m<n: lo=m+1
        else: hi=m
    return lo-1 if lo*lo>n else lo
