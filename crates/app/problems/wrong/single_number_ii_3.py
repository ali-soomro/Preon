# Single Number II
#
# Every number is in the list exactly three times, except for one that's there once.
# Return that one. Can you do it with only a few extra variables? The list can be very
# long, so counting each number separately is too slow.
#
# [2, 2, 3, 2] -> 3
#
# https://leetcode.com/problems/single-number-ii
# Press Cmd+B to run the tests, which are in tests/test_single_number_ii.py.


def find_single(n):
    r=0
    for i in range(32):
        if sum(x>>i&1 for x in n)%3: r|=1<<i
    return r
