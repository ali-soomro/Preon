# Minimum Number of Arrows to Burst Balloons
#
# Each balloon covers the wall from its first number to its second, both included. An
# arrow shot straight up at any point bursts every balloon that covers that point.
# Return the smallest number of arrows that bursts them all. The numbers can be as
# small and as big as fits in 32 bits.
#
# [[10, 16], [2, 8], [1, 6], [7, 12]] -> 2, for example at 6 and 11
#
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons
# Press Cmd+B to run the tests, which are in tests/test_minimum_number_of_arrows_to_burst_balloons.py.


def fewest_arrows(b):
    b=list(map(tuple,b)); c=0
    while b:
        p=max((e for x in b for e in x),key=lambda p:sum(s<=p<=e for s,e in b))
        b=[x for x in b if not x[0]<=p<=x[1]]; c+=1
    return c
