# Maximum Subarray
#
# Choose one or more numbers that are next to each other, so that their sum is as big
# as possible. Return that sum. It must be quick for long lists too.
#
# [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6, from 4, -1, 2, 1
#
# https://leetcode.com/problems/maximum-subarray
# Press Cmd+B to run the tests, which are in tests/test_maximum_subarray.py.


def max_sum(numbers):
    def go(a):
        if len(a) == 1: return a[0]
        m = len(a) // 2
        L = R = s = 0
        for x in reversed(a[:m]): s += x; L = max(L, s)
        s = 0
        for x in a[m:]: s += x; R = max(R, s)
        return max(go(a[:m]), go(a[m:]), L + R)
    return go(numbers)
