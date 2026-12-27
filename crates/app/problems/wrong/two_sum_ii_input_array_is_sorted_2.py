# Two Sum II
#
# The numbers are in order. Find the two that add up to the target, and return their
# positions, the smaller one first. Here positions count from 1. There's always
# exactly one answer. Try it without storing anything extra. The list can be very
# long, so trying every pair is too slow.
#
# [2, 7, 11, 15] and 9 -> [1, 2]
#
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted
# Press Cmd+B to run the tests, which are in tests/test_two_sum_ii_input_array_is_sorted.py.


def two_sum(numbers, target):
    for i, n in enumerate(numbers):
        if target - n in numbers: return [i + 1, numbers.index(target - n) + 1]
