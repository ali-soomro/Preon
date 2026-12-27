# Pow(x, n)
#
# Return x to the power of n, without ** or pow. n is a whole number, and can be
# negative. It must be quick even when n is in the billions, so multiplying n times
# isn't enough.
#
# 2 and 10 -> 1024, and 2 and -2 -> 0.25
#
# https://leetcode.com/problems/powx-n
# Press Cmd+B to run the tests, which are in tests/test_powx_n.py.


def power(x, n):
    if n < 0: return 1 / power(x, -n)
    answer = 1
    while n:
        if n % 2: answer *= x
        x *= x; n //= 2
    return answer
