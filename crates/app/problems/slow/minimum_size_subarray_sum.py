# Minimum Size Subarray Sum
#
# Find the shortest run of neighbouring numbers that adds up to the target or more.
# Return its length, or 0 if there isn't one. All the numbers are above zero. The list
# can be very long, so trying every start and end is too slow.
#
# 7 and [2, 3, 1, 2, 4, 3] -> 2, for 4 + 3
#
# https://leetcode.com/problems/minimum-size-subarray-sum
# Press Cmd+B to run the tests, which are in tests/test_minimum_size_subarray_sum.py.


def shortest_run(target, numbers):
    best = 0
    for i in range(len(numbers)):
        total = 0
        for j in range(i, len(numbers)):
            total += numbers[j]
            if total >= target:
                if not best or j - i + 1 < best: best = j - i + 1
                break
    return best
