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
    if all(n < 0 for n in numbers): return max(numbers)
    best = cur = 0
    for n in numbers:
        cur = max(0, cur + n); best = max(best, cur)
    return best
