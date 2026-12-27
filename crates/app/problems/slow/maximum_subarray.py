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
    best = numbers[0]
    for i in range(len(numbers)):
        total = 0
        for j in range(i, len(numbers)):
            total += numbers[j]; best = max(best, total)
    return best
