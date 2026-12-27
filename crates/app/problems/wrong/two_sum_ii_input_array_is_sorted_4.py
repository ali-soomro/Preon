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


def two_sum(n,t):
    from bisect import bisect_left
    for i,v in enumerate(n):
        j=bisect_left(n,t-v)
        if j<len(n) and n[j]==t-v: return [i+1,j+1]
