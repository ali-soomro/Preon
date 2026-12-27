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
    best, start, total = 0, 0, 0
    for i, n in enumerate(numbers):
        total += n
        while total > target: total -= numbers[start]; start += 1
        if total == target: best = min(best or i - start + 1, i - start + 1)
    return best
