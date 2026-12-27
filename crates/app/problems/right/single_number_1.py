# Single Number
#
# Every number is in the list exactly twice, except for one that's there once. Return
# that one. Can you do it without storing the numbers you've seen? The list can be
# very long, so counting each number separately is too slow.
#
# [4, 1, 2, 1, 2] -> 4
#
# https://leetcode.com/problems/single-number
# Press Cmd+B to run the tests, which are in tests/test_single_number.py.


def find_single(n):
    n=sorted(n)
    for i in range(0,len(n)-1,2):
        if n[i]!=n[i+1]: return n[i]
    return n[-1]
